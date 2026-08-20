import os
import json
import shutil
import datetime
from jinja2 import Environment, FileSystemLoader

def mock_url_for(endpoint, filename=None, **kwargs):
    if endpoint == 'static':
        return f"/static/{filename}"
    return f"/{endpoint}"

def normalize_profile(p):
    p = dict(p or {})
    if 'bio' not in p and 'summary' in p:
        p['bio'] = p['summary']
    if 'social' not in p:
        contact = p.get('contact', {})
        linkedin = contact.get('linkedin', 'https://linkedin.com/in/miguel-carvajal')
        if linkedin and not linkedin.startswith('http'):
            linkedin = f"https://{linkedin}"
        p['social'] = {
            'github': p.get('github', 'https://github.com/krvax'),
            'linkedin': linkedin
        }
    return p

def main():
    repo_dir = os.path.dirname(os.path.abspath(__file__))
    dist_dir = os.path.join(repo_dir, "dist")
    site_data_path = os.path.join(repo_dir, "site_data.json")

    if not os.path.exists(site_data_path):
        print(f"Error: {site_data_path} not found.")
        return

    with open(site_data_path, "r", encoding="utf-8") as f:
        site_data = json.load(f)

    # Clean and create dist directory
    if os.path.exists(dist_dir):
        shutil.rmtree(dist_dir)
    os.makedirs(dist_dir, exist_ok=True)
    os.makedirs(os.path.join(dist_dir, "es"), exist_ok=True)

    # Copy static assets
    static_src = os.path.join(repo_dir, "static")
    static_dist = os.path.join(dist_dir, "static")
    if os.path.exists(static_src):
        shutil.copytree(static_src, static_dist)

    # Setup Jinja2 Environment
    env = Environment(loader=FileSystemLoader(os.path.join(repo_dir, "templates")))
    template = env.get_template("index.html")

    # 1. Render English (dist/index.html)
    data_en = site_data.get("en", {})
    ui_en = dict(data_en.get("ui", {}))
    ui_en["lang_toggle_url"] = "/es/"
    profile_en = normalize_profile(data_en.get("profile", {}))
    
    html_en = template.render(
        lang="en",
        ui=ui_en,
        profile=profile_en,
        projects=data_en.get("projects", []),
        skills=data_en.get("skills", {}),
        datetime=datetime,
        url_for=mock_url_for
    )
    html_en = html_en.replace('href="/download-cv"', 'href="/static/assets/CV-Miguel-Carvajal.pdf"')
    
    with open(os.path.join(dist_dir, "index.html"), "w", encoding="utf-8") as f:
        f.write(html_en)

    # 2. Render Spanish (dist/es/index.html)
    data_es = site_data.get("es", {})
    ui_es = dict(data_es.get("ui", {}))
    ui_es["lang_toggle_url"] = "/"
    profile_es = normalize_profile(data_es.get("profile", {}))

    html_es = template.render(
        lang="es",
        ui=ui_es,
        profile=profile_es,
        projects=data_es.get("projects", []),
        skills=data_es.get("skills", {}),
        datetime=datetime,
        url_for=mock_url_for
    )
    html_es = html_es.replace('href="/download-cv"', 'href="/static/assets/CV-Miguel-Carvajal.pdf"')

    with open(os.path.join(dist_dir, "es", "index.html"), "w", encoding="utf-8") as f:
        f.write(html_es)

    print("✅ Static site successfully built in dist/")

if __name__ == "__main__":
    main()
