from pathlib import Path
import subprocess

from PIL import Image, ImageDraw, ImageFont
from playwright.sync_api import sync_playwright
from docx import Document
from docx.shared import Inches

ROOT = Path(__file__).resolve().parent.parent
OUT = Path(__file__).resolve().parent
REPOSITORY_URL = "https://github.com/MuhammadBilalKhanMughal/todo-application"
git_status = subprocess.run(
    ["git", "status", "--short", "--branch"],
    cwd=ROOT,
    check=True,
    capture_output=True,
    text=True,
).stdout.strip()
git_log = subprocess.run(
    ["git", "log", "--oneline", "-5"],
    cwd=ROOT,
    check=True,
    capture_output=True,
    text=True,
).stdout.strip()
git_text = (
    f"PS> git status --short --branch\n{git_status}\n\n"
    f"PS> git log --oneline -5\n{git_log}"
)

with sync_playwright() as playwright:
    browser = playwright.chromium.launch(headless=True)
    desktop = browser.new_page(viewport={"width": 1440, "height": 1000})
    desktop.goto((ROOT / "index.html").as_uri(), wait_until="networkidle")
    desktop.screenshot(path=str(OUT / "desktop-output.png"), full_page=True)

    mobile = browser.new_page(viewport={"width": 390, "height": 844})
    mobile.goto((ROOT / "index.html").as_uri(), wait_until="networkidle")
    mobile.screenshot(path=str(OUT / "mobile-output.png"), full_page=True)

    repository = browser.new_page(viewport={"width": 1440, "height": 1000})
    repository.goto(REPOSITORY_URL, wait_until="networkidle")
    repository.screenshot(
        path=str(OUT / "github-repository.png"),
        full_page=False,
    )
    browser.close()

font = ImageFont.truetype(r"C:\Windows\Fonts\arial.ttf", 18)
git_image = Image.new("RGB", (1400, 520), "white")
draw = ImageDraw.Draw(git_image)
draw.rectangle((0, 0, 1399, 519), outline="#94a3b8", width=2)
draw.text((30, 25), git_text, font=font, fill="#111827", spacing=8)
git_image.save(OUT / "git-commands-output.png")

code = (ROOT / "index.html").read_text(encoding="utf-8")
code_image = Image.new("RGB", (1400, 900), "white")
draw = ImageDraw.Draw(code_image)
draw.rectangle((0, 0, 1399, 899), outline="#94a3b8", width=2)
draw.text(
    (25, 20),
    "index.html - semantic HTML structure",
    font=ImageFont.truetype(r"C:\Windows\Fonts\arial.ttf", 24),
    fill="#1d4ed8",
)
small_font = ImageFont.truetype(r"C:\Windows\Fonts\consola.ttf", 13)
y = 65
for line in code.splitlines()[:48]:
    draw.text((25, y), line[:115], font=small_font, fill="#1f2937")
    y += 16
code_image.save(OUT / "html-code.png")

document = Document()
document.add_heading("Hands-on Exercise No. 1", 0)
document.add_heading("Todo Application - My Daily Tasks", 1)
document.add_paragraph("DigiSkills 3.0 Batch-05")
document.add_paragraph("Full Stack Development with MERN")

document.add_heading("Project Overview", 1)
document.add_paragraph(
    "This submission contains a static, responsive Todo Application built with "
    "semantic HTML elements and CSS. JavaScript functionality is intentionally omitted "
    "because this exercise is limited to structure and design."
)

document.add_heading("Question 1 - Todo Application", 1)
document.add_heading("HTML Structure", 2)
document.add_picture(str(OUT / "html-code.png"), width=Inches(6.5))
document.add_paragraph(
    "The page uses header, main, section, form, ul/li, time, and footer semantic elements."
)

document.add_heading("Desktop Browser Output", 2)
document.add_picture(str(OUT / "desktop-output.png"), width=Inches(6.5))

document.add_heading("Mobile Browser Output", 2)
document.add_picture(str(OUT / "mobile-output.png"), width=Inches(3.25))

document.add_heading("CSS Styling and Responsive Design", 2)
document.add_paragraph(
    "The stylesheet provides separate colors for Low, Medium, and High priorities, "
    "line-through styling for completed tasks, Grid/Flexbox layouts, and breakpoints "
    "for tablet and mobile screens."
)

document.add_heading("Question 2 - Git and GitHub", 1)
document.add_heading("Git Initialization and Status", 2)
document.add_picture(str(OUT / "git-commands-output.png"), width=Inches(6.5))

document.add_heading("Commit History", 2)
document.add_paragraph(git_log)

document.add_heading("GitHub Repository", 2)
document.add_paragraph(
    f"Public repository: {REPOSITORY_URL}"
)
document.add_paragraph(
    "Publish commands: git remote add origin "
    f"{REPOSITORY_URL}.git; git push -u origin main"
)
document.add_heading("GitHub Repository Screenshot", 3)
document.add_picture(str(OUT / "github-repository.png"), width=Inches(6.5))

document.save(ROOT / "Todo_Application_Solution.docx")
