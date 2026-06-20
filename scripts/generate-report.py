from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION_START
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt


ROOT = Path(__file__).resolve().parents[1]
REPORT_DIR = ROOT / "report"
SCREENSHOT_DIR = ROOT / "screenshots"
DOCX_PATH = REPORT_DIR / "Adaptive_UI_AI_HCI_Report.docx"
MD_PATH = REPORT_DIR / "Adaptive_UI_AI_HCI_Report.md"

TITLE = "Adaptive User Interfaces Using Artificial Intelligence for Human-Computer Interaction"
COURSE = "2026 Summer - Artificial Intelligence for Human-Computer Interaction (MSAI-631-A01) - First Bi-term"
ASSIGNMENT = "Adaptive UI using AI/HCI Project"
GITHUB_PLACEHOLDER = "[Insert GitHub Repository URL Here]"


REPORT_SECTIONS = [
    (
        "Abstract",
        [
            "This report presents AI-Adaptive Study Dashboard, a browser-based adaptive user interface prototype created for the Adaptive UI using AI/HCI Project assignment. The solution demonstrates how a lightweight AI-inspired, rule-based adaptation engine can personalize interface density, recommendations, accessibility styling, and explanatory feedback without using a paid external artificial intelligence API. The project supports Beginner, Intermediate, and Advanced user profiles; Learn Fast, Reduce Stress, and Deep Focus goals; Default, Large Text, and High Contrast accessibility preferences; local behavior tracking; and localStorage persistence. The report defines adaptive user interfaces, intelligent user interfaces, and AI-based adaptive human-computer interaction; explains the implementation steps and adaptive logic; discusses usability, accessibility, privacy, and ethical considerations; and includes real browser screenshots captured from the running project with Playwright.",
        ],
    ),
    (
        "Introduction",
        [
            "Artificial intelligence is increasingly part of human-computer interaction because contemporary interfaces can do more than display static controls. They can infer user goals, personalize content, change layout density, explain recommendations, and support accessibility preferences. From an HCI perspective, however, adaptation is useful only when the system remains understandable, controllable, and aligned with human needs. Human-centered design emphasizes interactive systems that are useful, usable, accessible, and appropriate for the people and contexts in which they are used (International Organization for Standardization, 2019). Similarly, HCI researchers have argued that user interface design should support effectiveness, learnability, user control, and feedback rather than treating technology as a purely technical artifact (Shneiderman et al., 2016).",
            "The software artifact created for this assignment is AI-Adaptive Study Dashboard. The project is a local browser application built with HTML, CSS, and JavaScript. It does not use cloud services, paid APIs, or remote data processing. Instead, it uses a transparent rule-based adaptation engine to demonstrate AI/HCI concepts in a safe and inspectable way. The interface adapts based on user profile, learning goal, accessibility preference, preferred study time, and interaction behavior. This makes the project suitable for demonstrating adaptive UI principles, intelligent user interface concepts, and privacy-conscious local personalization.",
        ],
    ),
    (
        "Definition of Adaptive User Interfaces",
        [
            "An adaptive user interface is an interface that changes its presentation, content, guidance, or interaction flow based on information about the user, task, device, context, or observed behavior. Adaptive UIs differ from simple customization because the system participates in deciding how the interface should change. Customization gives the user manual configuration controls, while adaptation uses user modeling or inference to adjust the experience. For example, an adaptive interface may simplify a dashboard for a novice, expose more advanced metrics for an expert, enlarge text for readability, or reduce distractions during a focus-oriented task.",
            "Gajos, Weld, and Wobbrock (2010) demonstrated this idea through work on Supple, a system for automatically generating personalized user interfaces. Their work is important because it shows that interface structure can be adapted to users' abilities, preferences, and device constraints rather than being fixed for every user. In the AI-Adaptive Study Dashboard, this principle appears when the Beginner profile reduces advanced metrics and increases guidance, while the Advanced profile exposes denser information and performance signals.",
        ],
    ),
    (
        "Definition of AI-Based Adaptive Human-Computer Interaction",
        [
            "AI-based adaptive human-computer interaction refers to interactive systems that use artificial intelligence methods, user modeling, rules, predictive scoring, or context-aware reasoning to adjust the interaction between people and computers. The AI element does not always need to be a large machine learning model. For an educational prototype, a lightweight rule-based model can still demonstrate the HCI concept of an intelligent system interpreting user state and changing the interface accordingly.",
            "Jameson (2008) described adaptive interfaces and agents as systems that use information about users and interaction contexts to improve support. In this project, the adaptation engine combines explicit preferences and behavioral signals. It reads the selected user level, selected goal, accessibility mode, preferred study block, and interaction count. It then calculates a recommended layout such as guided, balanced, dense, calm, or focus. The key HCI requirement is that the user can understand why the adaptation happened, so the system displays an AI Adaptation Engine explanation panel.",
        ],
    ),
    (
        "Intelligent User Interfaces and Their Relationship to Adaptive UIs",
        [
            "Intelligent user interfaces are interfaces that apply artificial intelligence, knowledge representation, user modeling, natural language processing, planning, or agent-based techniques to make interaction more effective. Maybury and Wahlster (1998) framed intelligent user interfaces as a research area connecting AI capabilities with interface design. Adaptive UIs are closely related because adaptation is one practical behavior an intelligent interface can perform. An intelligent interface may not always be adaptive, but an adaptive interface often depends on some form of intelligence, inference, or user modeling.",
            "Horvitz (1999) argued for mixed-initiative user interfaces, where automated services and direct user action work together. This is an important design principle for adaptive UIs because too much automation can reduce user control. AI-Adaptive Study Dashboard follows a mixed-initiative approach: the interface adapts automatically, but the user can still directly change the profile, goal, accessibility mode, and time preference. The system therefore demonstrates intelligent adaptation without hiding control from the user.",
        ],
    ),
    (
        "Project Solution Overview",
        [
            "The project solution is a browser-based adaptive study dashboard. It contains a profile control panel, a recommended next-step card, adaptive study metrics, recommendation cards, task blocks, a local interaction log, and an AI Adaptation Engine panel. The interface has three user profiles: Beginner, Intermediate, and Advanced. It has three learning goals: Learn Fast, Reduce Stress, and Deep Focus. It also has three accessibility preferences: Default, Large Text, and High Contrast. These controls produce visible changes in dashboard density, guidance level, visual contrast, typography, and task emphasis.",
            "The project uses localStorage to remember preferences and interaction history in the user's browser. This means that when the page reloads, the dashboard can restore the previous adaptive state. The source code citation placeholder is Kongari, S. S. R. (2026). AI-Adaptive Study Dashboard [Source code]. GitHub. " + GITHUB_PLACEHOLDER + ". Additional source code citation guidance is included in SOURCE_CODE_CITATION.md.",
        ],
    ),
    (
        "Steps Taken to Create the Solution",
        [
            "The solution was created as a self-contained static web project. First, the HTML structure was designed around the major HCI elements required by the assignment: user profile selection, learning goal selection, accessibility preference, adaptive dashboard content, interaction logging, and explanation of adaptation. Second, CSS was added to create a professional responsive interface with cards, dashboard sections, accessible contrast, large-text support, and high-contrast mode. Third, JavaScript functions were implemented for loadPreferences(), savePreferences(), updateAdaptiveUI(), calculateAdaptation(), renderRecommendations(), and explainAdaptation().",
            "Fourth, localStorage was added so preferences survive a browser reload. Fifth, a Playwright screenshot script was created to run the application in a live browser and capture real screenshots after interactions. Sixth, README.md and SOURCE_CODE_CITATION.md were created to document the project, run instructions, adaptive UI features, screenshot evidence, GitHub placeholder, and AI assistance disclosure. Finally, this report was generated in Markdown and DOCX formats and included in the final ZIP archive.",
        ],
    ),
    (
        "How AI Improves User Experience",
        [
            "AI and AI-inspired adaptation can improve user experience by making interfaces more personalized, accessible, usable, efficient, and sensitive to cognitive load. Personalization helps users see information that matches their skill level and goal. Accessibility adaptation supports users who need larger text or stronger contrast. Usability improves when the interface reduces unnecessary options for beginners and exposes richer information for advanced users. Cognitive load can be reduced when the system hides distractions during Deep Focus mode or reduces alerts during Reduce Stress mode. Task efficiency improves when the dashboard highlights the next most relevant action.",
            "The project intentionally uses a lightweight AI-inspired rule-based adaptation engine rather than a paid external AI API. This is academically safe and technically appropriate because the goal is to demonstrate adaptive UI behavior, not to claim that a production machine learning model has been trained. The adaptive logic is transparent: Beginner produces guided layout and fewer advanced metrics; Advanced produces denser layout and advanced signals; Reduce Stress lowers cognitive load and emphasizes calmer tasks; Deep Focus hides distractions and emphasizes a focus block; Large Text increases typography scale; High Contrast changes the color system for stronger foreground and background separation.",
        ],
    ),
    (
        "Screenshots and Demonstration Evidence",
        [
            "The screenshots used in this report were captured from the live running browser version of the application using Playwright automation. They were not generated with an image-generation system and were not manually mocked. The screenshot files are stored in the screenshots directory and referenced by filename below: 01-default-dashboard.png, 02-beginner-large-text.png, 03-advanced-focus-mode.png, 04-high-contrast-adaptation.png, and 05-returning-user-localstorage.png.",
        ],
    ),
    (
        "Challenges and Limitations",
        [
            "The main limitation is that the project uses a rule-based model rather than a trained machine learning model. This limitation is acceptable for the assignment because the project is meant to demonstrate adaptive UI concepts locally without paid APIs or cloud services. However, it means the system does not learn from a large population of users or evaluate long-term user outcomes. Another limitation is that the interaction log is simple. A production system would need more careful event modeling, consent, data minimization, and user testing.",
            "A second challenge is avoiding confusing adaptation. If an interface changes too aggressively, users may lose trust or feel that the system is unpredictable. This is why the project includes an AI Adaptation Engine explanation panel. The panel explains the reasons for each adaptation in plain language and keeps the user aware of what the system inferred.",
        ],
    ),
    (
        "Ethical, Accessibility, and Privacy Considerations",
        [
            "Adaptive interfaces raise ethical and privacy questions because they use information about users to change the experience. The project reduces privacy risk by keeping preferences and interaction logs in localStorage. No server, cloud service, or external AI API receives the user's selected profile, accessibility mode, behavior log, or screenshots. This local-only design supports data minimization, but it also requires transparency because localStorage can persist data on the same device until cleared.",
            "Accessibility is addressed through Large Text and High Contrast modes. Large Text increases readability by scaling typography and spacing. High Contrast changes the visual palette to stronger black, white, and yellow combinations. These modes demonstrate accessibility-conscious adaptation, but they are not a substitute for full accessibility testing. A production version would need keyboard testing, screen reader testing, color contrast validation, reduced-motion review, and user research with people who have different accessibility needs. W3C accessibility guidance emphasizes perceivable, operable, understandable, and robust interfaces (World Wide Web Consortium, 2023).",
        ],
    ),
    (
        "AI-Based Tools Disclosure",
        [
            "AI-based tools, including ChatGPT/Codex, were used to assist with planning, drafting, code generation, debugging, and report organization. The final implementation and report were reviewed and edited by the student. The software itself does not call ChatGPT, Codex, or any paid external AI API. The project uses local JavaScript rules to demonstrate adaptation.",
            "The project source code should be cited using the guidance in SOURCE_CODE_CITATION.md. The GitHub repository URL placeholder for the final submitted repository is " + GITHUB_PLACEHOLDER + ".",
        ],
    ),
    (
        "Conclusion",
        [
            "AI-Adaptive Study Dashboard demonstrates how adaptive user interface concepts can be implemented in a practical browser application. The system adapts content, layout density, accessibility presentation, and recommendations based on profile, goal, accessibility preference, and behavior. It also explains its changes through an AI Adaptation Engine panel, which supports transparency and user control. From an HCI perspective, the most important result is not simply that the interface changes, but that the changes are understandable, reversible, useful, and privacy-conscious.",
        ],
    ),
]


FIGURES = [
    ("01-default-dashboard.png", "Figure 1. Default adaptive dashboard."),
    ("02-beginner-large-text.png", "Figure 2. Beginner profile with large text."),
    ("03-advanced-focus-mode.png", "Figure 3. Advanced profile with deep focus mode."),
    ("04-high-contrast-adaptation.png", "Figure 4. High contrast accessibility adaptation."),
    ("05-returning-user-localstorage.png", "Figure 5. Returning-user state using localStorage persistence."),
]


REFERENCES = [
    "Gajos, K. Z., Weld, D. S., & Wobbrock, J. O. (2010). Automatically generating personalized user interfaces with Supple. Artificial Intelligence, 174(12-13), 910-950. https://doi.org/10.1016/j.artint.2010.05.005",
    "Horvitz, E. (1999). Principles of mixed-initiative user interfaces. In Proceedings of the SIGCHI Conference on Human Factors in Computing Systems (pp. 159-166). ACM. https://doi.org/10.1145/302979.303030",
    "International Organization for Standardization. (2019). ISO 9241-210:2019 Ergonomics of human-system interaction - Part 210: Human-centred design for interactive systems. https://www.iso.org/standard/77520.html",
    "Jameson, A. (2008). Adaptive interfaces and agents. In A. Sears & J. A. Jacko (Eds.), The human-computer interaction handbook: Fundamentals, evolving technologies, and emerging applications (2nd ed., pp. 433-458). CRC Press.",
    "Maybury, M. T., & Wahlster, W. (Eds.). (1998). Readings in intelligent user interfaces. Morgan Kaufmann.",
    "Shneiderman, B., Plaisant, C., Cohen, M. S., Jacobs, S., Elmqvist, N., & Diakopoulos, N. (2016). Designing the user interface: Strategies for effective human-computer interaction (6th ed.). Pearson.",
    "World Wide Web Consortium. (2023). Web Content Accessibility Guidelines (WCAG) 2.2. https://www.w3.org/TR/WCAG22/",
]


def write_markdown():
    lines = [
        f"# {TITLE}",
        "",
        "**Student:** Sai Shiva Reddy Kongari",
        "",
        "**Course:** " + COURSE,
        "",
        "**Assignment:** " + ASSIGNMENT,
        "",
        "**GitHub Repository URL:** " + GITHUB_PLACEHOLDER,
        "",
    ]
    for heading, paragraphs in REPORT_SECTIONS:
        lines.append(f"## {heading}")
        lines.append("")
        for paragraph in paragraphs:
            lines.append(paragraph)
            lines.append("")
        if heading == "Screenshots and Demonstration Evidence":
            for file_name, caption in FIGURES:
                lines.append(f"![{caption}](../screenshots/{file_name})")
                lines.append("")
                lines.append(f"*{caption} File: `{file_name}`.*")
                lines.append("")
    lines.extend(["## References", ""])
    for reference in REFERENCES:
        lines.append(reference)
        lines.append("")
    MD_PATH.write_text("\n".join(lines), encoding="utf-8")


def set_cell_shading(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), fill)
    tc_pr.append(shd)


def add_page_number(section):
    paragraph = section.footer.paragraphs[0]
    paragraph.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    run = paragraph.add_run()
    fld_char_begin = OxmlElement("w:fldChar")
    fld_char_begin.set(qn("w:fldCharType"), "begin")
    instr_text = OxmlElement("w:instrText")
    instr_text.set(qn("xml:space"), "preserve")
    instr_text.text = "PAGE"
    fld_char_end = OxmlElement("w:fldChar")
    fld_char_end.set(qn("w:fldCharType"), "end")
    run._r.append(fld_char_begin)
    run._r.append(instr_text)
    run._r.append(fld_char_end)


def configure_document(doc):
    section = doc.sections[0]
    section.top_margin = Inches(1)
    section.bottom_margin = Inches(1)
    section.left_margin = Inches(1)
    section.right_margin = Inches(1)
    add_page_number(section)

    styles = doc.styles
    normal = styles["Normal"]
    normal.font.name = "Times New Roman"
    normal._element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
    normal.font.size = Pt(12)
    normal.paragraph_format.line_spacing = 2
    normal.paragraph_format.space_after = Pt(0)

    for style_name in ["Heading 1", "Heading 2", "Heading 3"]:
        style = styles[style_name]
        style.font.name = "Times New Roman"
        style._element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
        style.font.size = Pt(12)
        style.font.bold = True
        style.font.color.rgb = None
        style.paragraph_format.line_spacing = 2
        style.paragraph_format.space_before = Pt(0)
        style.paragraph_format.space_after = Pt(0)


def add_run(paragraph, text, bold=False, italic=False, size=12):
    run = paragraph.add_run(text)
    run.font.name = "Times New Roman"
    run._element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    return run


def add_title_line(doc, text, bold=False):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.line_spacing = 2
    add_run(p, text, bold=bold)


def add_heading(doc, text):
    p = doc.add_paragraph()
    p.style = doc.styles["Heading 1"]
    add_run(p, text, bold=True)


def add_body_paragraph(doc, text, first_line=True):
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 2
    p.paragraph_format.space_after = Pt(0)
    if first_line:
        p.paragraph_format.first_line_indent = Inches(0.5)
    add_run(p, text)


def add_reference(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 2
    p.paragraph_format.left_indent = Inches(0.5)
    p.paragraph_format.first_line_indent = Inches(-0.5)
    add_run(p, text)


def add_figures(doc):
    add_heading(doc, "Screenshots and Demonstration Evidence")
    for paragraph in REPORT_SECTIONS[8][1]:
        add_body_paragraph(doc, paragraph)
    doc.add_page_break()

    # APA allows figures to be placed after discussion. A two-column evidence grid keeps
    # each live screenshot readable while preventing the report from becoming mostly blank pages.
    table = doc.add_table(rows=3, cols=2)
    table.autofit = False
    for row in table.rows:
        for cell in row.cells:
            cell.width = Inches(3.1)
            set_cell_shading(cell, "FFFFFF")

    for index, (file_name, caption) in enumerate(FIGURES):
        cell = table.cell(index // 2, index % 2)
        path = SCREENSHOT_DIR / file_name
        p_caption = cell.paragraphs[0]
        p_caption.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_caption.paragraph_format.line_spacing = 1.0
        add_run(p_caption, caption, italic=True, size=9)
        p_file = cell.add_paragraph()
        p_file.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_file.paragraph_format.line_spacing = 1.0
        add_run(p_file, file_name, size=8)
        p_image = cell.add_paragraph()
        p_image.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_image.paragraph_format.line_spacing = 1.0
        run = p_image.add_run()
        run.add_picture(str(path), width=Inches(2.1))


def build_docx():
    doc = Document()
    configure_document(doc)

    add_title_line(doc, TITLE, bold=True)
    add_title_line(doc, "Sai Shiva Reddy Kongari")
    add_title_line(doc, "University of the Cumberlands")
    add_title_line(doc, COURSE)
    add_title_line(doc, ASSIGNMENT)
    add_title_line(doc, "Dr. Alan Dennis")
    add_title_line(doc, "June 20, 2026")
    doc.add_page_break()

    for heading, paragraphs in REPORT_SECTIONS:
        if heading == "Screenshots and Demonstration Evidence":
            add_figures(doc)
            continue
        add_heading(doc, heading)
        for paragraph in paragraphs:
            add_body_paragraph(doc, paragraph)

    doc.add_page_break()
    add_heading(doc, "References")
    for reference in REFERENCES:
        add_reference(doc, reference)

    doc.save(DOCX_PATH)


def main():
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    missing = [file_name for file_name, _ in FIGURES if not (SCREENSHOT_DIR / file_name).exists()]
    if missing:
        raise FileNotFoundError("Missing live browser screenshots: " + ", ".join(missing))
    write_markdown()
    build_docx()
    print(MD_PATH)
    print(DOCX_PATH)


if __name__ == "__main__":
    main()
