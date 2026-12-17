#!/usr/bin/env python3
"""Crea un curso de Odoo eLearning (website_slides) a partir de curso.json.

Uso:
    python3 cargar_curso_odoo.py --url https://miempresa.odoo.com --db miempresa \
        --user admin@miempresa.cl --key MI_API_KEY [--json curso.json] [--publish]

- La API key se crea en Odoo: Mi perfil > Seguridad de la cuenta > Nueva clave API.
- Requiere tener instalado el módulo eLearning (website_slides).
- Compatible con Odoo 16, 17 y 18 (detecta los nombres de campos).
- Por defecto el curso queda SIN publicar, para que lo revises antes.
"""
import argparse
import base64
import json
import os
import sys
import xmlrpc.client


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--url", required=True)
    ap.add_argument("--db", required=True)
    ap.add_argument("--user", required=True)
    ap.add_argument("--key", required=True, help="API key o contraseña")
    ap.add_argument("--json", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "curso.json"))
    ap.add_argument("--publish", action="store_true", help="Publicar curso y lecciones")
    args = ap.parse_args()

    url = args.url.rstrip("/")
    common = xmlrpc.client.ServerProxy(f"{url}/xmlrpc/2/common")
    uid = common.authenticate(args.db, args.user, args.key, {})
    if not uid:
        sys.exit("Error: no se pudo autenticar. Revisa URL, base de datos, usuario y API key.")
    models = xmlrpc.client.ServerProxy(f"{url}/xmlrpc/2/object", allow_none=True)

    def call(model, method, *a, **kw):
        return models.execute_kw(args.db, uid, args.key, model, method, list(a), kw)

    if not call("ir.module.module", "search_count", [("name", "=", "website_slides"), ("state", "=", "installed")]):
        sys.exit("Error: el módulo eLearning (website_slides) no está instalado.")

    with open(args.json, encoding="utf-8") as f:
        data = json.load(f)
    base_dir = os.path.dirname(os.path.abspath(args.json))

    slide_fields = call("slide.slide", "fields_get", attributes=["type", "selection"])
    cat_field = "slide_category" if "slide_category" in slide_fields else "slide_type"
    cat_values = [v[0] for v in slide_fields[cat_field].get("selection", [])]
    article_cat = "article" if "article" in cat_values else "webpage"
    quiz_cat = "quiz" if "quiz" in cat_values else article_cat
    pub = args.publish

    c = data["course"]
    channel_vals = {
        "name": c["name"],
        "description": c.get("description", ""),
        "channel_type": "training",
        "enroll": c.get("enroll", "public"),
        "is_published": pub,
    }
    channel_fields = call("slide.channel", "fields_get", attributes=["type"])
    if "visibility" in channel_fields and c.get("visibility"):
        channel_vals["visibility"] = c["visibility"]
    if "description_short" in channel_fields:
        channel_vals["description_short"] = c.get("description", "")
    cover = c.get("cover_image")
    if cover and os.path.exists(os.path.join(base_dir, cover)) and "image_1920" in channel_fields:
        with open(os.path.join(base_dir, cover), "rb") as f:
            channel_vals["image_1920"] = base64.b64encode(f.read()).decode()
    if c.get("tags") and "tag_ids" in channel_fields:
        tag_ids = []
        for t in c["tags"]:
            found = call("slide.channel.tag", "search", [("name", "=", t)], limit=1)
            if not found:
                groups = call("slide.channel.tag.group", "search", [], limit=1)
                if not groups:
                    groups = [call("slide.channel.tag.group", "create", {"name": "Temas"})]
                found = [call("slide.channel.tag", "create", {"name": t, "group_id": groups[0]})]
            tag_ids.append(found[0])
        channel_vals["tag_ids"] = [(6, 0, tag_ids)]

    channel_id = call("slide.channel", "create", channel_vals)
    print(f"Curso creado (id {channel_id}): {c['name']}")

    seq = [0]

    def new_slide(vals):
        seq[0] += 1
        vals.update({"channel_id": channel_id, "sequence": seq[0], "is_published": pub})
        return call("slide.slide", "create", vals)

    for sec in data["sections"]:
        new_slide({"name": sec["name"], "is_category": True})
        print(f"  Sección: {sec['name']}")
        for les in sec["lessons"]:
            vals = {"name": les["name"], cat_field: article_cat, "html_content": les["html"]}
            if "completion_time" in slide_fields and les.get("minutes"):
                vals["completion_time"] = les["minutes"] / 60.0
            new_slide(vals)
            print(f"    Lección: {les['name']}")
        q = sec.get("quiz")
        if q:
            questions = []
            for i, qq in enumerate(q["questions"], 1):
                answers = [(0, 0, {"text_value": a["text"], "is_correct": a["correct"],
                                   "comment": a.get("comment", ""), "sequence": j})
                           for j, a in enumerate(qq["answers"], 1)]
                questions.append((0, 0, {"question": qq["question"], "sequence": i, "answer_ids": answers}))
            vals = {"name": q["name"], cat_field: quiz_cat, "question_ids": questions}
            if quiz_cat != "quiz":
                vals["html_content"] = "<p>Responde las preguntas para completar esta sección.</p>"
            new_slide(vals)
            print(f"    Cuestionario: {q['name']} ({len(q['questions'])} preguntas)")

    pdf = c.get("attach_pdf")
    if pdf and os.path.exists(os.path.join(base_dir, pdf)):
        with open(os.path.join(base_dir, pdf), "rb") as f:
            b64 = base64.b64encode(f.read()).decode()
        new_slide({"name": "Material de apoyo", "is_category": True})
        vals = {"name": c.get("pdf_lesson_name", "Guía en PDF"), cat_field: "document"}
        if "binary_content" in slide_fields:  # Odoo 17+
            vals.update({"source_type": "local_file", "binary_content": b64})
        else:  # Odoo 16
            vals["datas"] = b64
        if "is_preview" in slide_fields:
            vals["is_preview"] = True
        new_slide(vals)
        print(f"    PDF adjunto: {pdf}")

    print(f"\nListo. Revisa el curso en: {url}/odoo/action-website_slides.slide_channel_action_overview "
          f"(o eLearning > Cursos). Estado: {'publicado' if pub else 'sin publicar'}.")


if __name__ == "__main__":
    main()
