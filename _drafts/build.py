#!/usr/bin/env python3
"""Generates the static pages for cvooss.github.io.

Edit the content below, then run:   python3 tools/build.py
The output is plain HTML that GitHub Pages serves as-is (no build step on GitHub).
"""
import html
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "Caroline Vooss"
EMAIL = "vooss.c@northeastern.edu"
LINKEDIN = "https://www.linkedin.com/in/cvooss"
GITHUB = "https://github.com/cvooss"
RESUME = "assets/Caroline-Vooss-Resume.pdf"
HAS_RESUME = os.path.exists(os.path.join(ROOT, RESUME))

TINTS = {"sky": "#BFE6F7", "mint": "#C9F0DC", "blush": "#FFD3C7", "lilac": "#E3D9F7", "sun": "#FFE9A8"}

# ---------------------------------------------------------------- projects
PROJECTS = [
    {
        "slug": "chuck",
        "title": "CHUCK: A Universal Testing Machine",
        "short": "A lab-built force tester for food samples, made on a small budget and documented so other offices can build their own.",
        "date": "Summer 2026",
        "org": "Cuisinart, Advanced Concepts Engineering",
        "role": "Mechanical design, CAD, electronics, documentation",
        "tools": "SolidWorks, Arduino, 3D printing (PLA/PETG)",
        "tags": ["Mechanical", "Electronics"],
        "tint": "sky",
        "key": ("Est. cost to build", "$431"),
        "card_img": "chuck/sample-test.jpg",
        "card_pos": "50% 62%",
        "card_alt": "The CHUCK testing machine pressing a probe into a cube of food on its fixture plate",
        "featured": True,
        "sections": [
            ("The problem", """<p>Testing how well an appliance performs means measuring the force it applies to real samples. A commercial universal testing machine was out of budget, and the team needed one that was reliable, automatic, and simple enough for other offices to copy.</p>
<p>CHUCK stands for <strong>Calculated Hardness Under Controlled Dynamics</strong>. It applies a controlled force or displacement to a sample and records the result.</p>"""),
            ("My role", """<p>I designed the mechanical system and modeled every custom part in SolidWorks. I worked with other engineers to program the controls, and I wrote the build workbook that lets other offices make their own.</p>"""),
            ("How it works", """<ul>
<li><strong>Drive:</strong> a NEMA 23 stepper motor and driver move a carriage along a linear rail.</li>
<li><strong>Sensing:</strong> an S-type load cell and amplifier read force, and two limit switches set the travel bounds.</li>
<li><strong>Controls:</strong> an Arduino Uno with a small color touchscreen shield runs a state-machine interface. The carriage homes against a limit switch before any test can start.</li>
<li><strong>Structure:</strong> a plywood base, steel guide rods, and 3D-printed PLA and PETG parts. The printed electronics box doubles as the rail's mounting bracket, so there is no separate metal frame.</li>
</ul>"""),
            ("Design decisions", """<ul>
<li><strong>Sized for the real job.</strong> Food samples should never exceed about 100 N. I chose a 50 kg load cell on purpose, so the machine has headroom if stronger tests come up later. If they do, the printed parts can be reprinted in SLA.</li>
<li><strong>Triangle to arch.</strong> My CAD started with a triangular top plate. The built machine uses an arched one, which used less material and was stronger once outer ribs were added.</li>
<li><strong>Printed box as the frame.</strong> Skipping the aluminum extrusion cut cost and assembly time, and the box already had to house the electronics.</li>
</ul>"""),
            ("Building and testing", """<p>Each build stage ends with a quick check before moving on. I calibrated the load cell on the bench with known weights, using two different weights to confirm it tracked across the range, before mounting it. Power rails were checked with a multimeter, the three ground nets were checked for continuity, and the limit switches were verified before any motorized move. A final integration check confirms homing, tare, a short test cycle, and that both limit switches stop motion immediately.</p>"""),
            ("Result", """<ul>
<li>A working machine for testing appliance performance, built for an estimated <strong>$431</strong> before tax and shipping.</li>
<li>A step-by-step workbook with a shopping list, assembly, wiring, tests, and troubleshooting so other offices can build a second or third machine.</li>
</ul>"""),
        ],
        "videos_title": "In action",
        "videos": [
            ("chuck-test-run", "A test run: the probe lowers into a small food sample while the screen shows live readings."),
            ("chuck-test-short", "A short run, with the display showing force and displacement."),
            ("chuck-test-long", "A full-length test, 71 seconds."),
        ],
        "galleries": [
            ("The machine", [
                ("chuck/sample-test.jpg", "A white probe on the load cell pressing into a cube of food on the fixture plate, with a printed arched crosshead above.", "Testing a food sample: the load cell and probe press down on a cube of food on the fixture plate."),
                ("chuck/round-tip.jpg", "The testing machine with a rounded white probe attached under the load cell.", "Full machine with a rounded probe."),
                ("chuck/pin-tip.jpg", "The testing machine with a thin pin-shaped probe attached under the load cell.", "Pin-style probe."),
                ("chuck/wedge-tip.jpg", "The testing machine with a wedge-shaped white probe attached under the load cell.", "Wedge-style probe."),
                ("chuck/rear.jpg", "Rear view of the machine showing the stepper motor, printed top plate, screw, and the large printed electronics box.", "Rear view: the printed electronics box holds the wiring and doubles as the rail's mounting bracket."),
                ("chuck/triangle-plate.jpg", "The testing machine with a triangular printed top plate above the stepper motor.", "A build with the triangular top plate."),
            ]),
            ("Electronics", [
                ("chuck/wiring-overview.jpg", "Full wiring diagram showing the Arduino, driver, load cell amplifier, limit switches, stepper motor, and power supplies.", "Full system wiring, with three labeled ground nets."),
                ("chuck/wiring-driver.jpg", "Stepper driver terminals labeled with the Arduino pins and ground nets they connect to.", "Stepper driver connections."),
                ("chuck/wiring-loadcell-amp.jpg", "Load cell amplifier board labeled with its load cell outputs and Arduino inputs.", "Load cell amplifier connections."),
            ]),
        ],
        "links": [],
    },
    {
        "slug": "biobus",
        "title": "BioBus Interactive Museum Exhibit",
        "short": "A sustainability game for kids ages 6 to 12, built under $100: match power cells to power sources and drive a bus to the finish line.",
        "date": "February to April 2024",
        "org": "Northeastern University GE 1501/1502 final project",
        "role": "Led ideation and mechanical design; built the frame, game pieces, and conveyor",
        "tools": "3D printing, laser and vinyl cutting, woodshop, MATLAB, Arduino IDE, C++, RFID",
        "tags": ["Experience Design", "Mechanical", "Electronics"],
        "tint": "lilac",
        "key": ("Budget", "Under $100"),
        "card_img": "biobus/final-exhibit.jpg",
        "card_alt": "The finished BioBus exhibit with a paw-print table and a display board",
        "featured": True,
        "sections": [
            ("The task", """<p>Use the Engineering Design Process to ideate, design, and build a museum exhibit that teaches sustainability to students ages 6 to 12.</p>"""),
            ("Constraints", """<ul>
<li>Cost under $100 to build</li>
<li>Fits inside an IKEA zipped bag (27.6" L x 13.8" W x 16.5") when disassembled</li>
<li>Fits on a 36" W x 28" L tabletop when assembled</li>
<li>Accessible to students of all abilities</li>
<li>Uses a 3D printed element, a laser cut element, MATLAB, and Arduino IDE with C++</li>
<li>Interactive, so visitors learn by doing</li>
</ul>"""),
            ("The solution", """<p>My team built an exhibit themed around <a href="http://biobus.org/">BioBus</a>, a nonprofit that teaches kids in grades K-12 about the biological sciences. The theme came from my high school internship there, where I researched how climate change affects aquatic model organisms (<a href="https://www.explore.biobus.org/projects/how-basic-are-daphnia%3F">read the research</a>).</p>
<p>Players pair power cells with their power sources to move a 3D printed school bus along a dual-motor conveyor belt to the finish line. RFID tags in the game pieces send a signal to the computer, which says whether the match is correct. If it is, the screen shows the pros and cons of that power source and cell combination. The bus moves forward or backward depending on whether the choice was sustainable and efficient.</p>"""),
            ("My role", """<p>I led ideation, development, and design of all mechanical components, through 3D modeling and printing, laser and vinyl cutting, and woodshop tools. I built every constructed part: the exhibit frame, the game pieces with RFID integration, and the conveyor belt system.</p>"""),
        ],
        "gallery_title": "Process",
        "gallery": [
            ("biobus/ideation.jpg", "Whiteboard sketch of the BioBus exhibit layout with dimensions.", "Original project ideation."),
            ("biobus/conveyor-ideation.jpg", "Whiteboard sketches of a conveyor belt mechanism.", "Conveyor belt ideation."),
            ("biobus/conveyor-prototype.jpg", "A chain loop, gear, and plywood parts on a workbench.", "Conveyor belt early prototype."),
            ("biobus/baseplate.jpg", "Students working at tables in a makerspace.", "Finalizing the design of the baseplate."),
            ("biobus/final-exhibit.jpg", "The finished exhibit in front of a display board, with a paw-print table.", "Final exhibit (monitor excluded)."),
            ("biobus/playing.jpg", "A visitor placing a game piece on the exhibit while a laptop shows feedback.", "Showing a student how to play."),
        ],
        "links": [("Read the full report", "https://docs.google.com/document/d/1Fir0DORe0QNVviwsUzmAjpkDsN_OKbDbrJ_XTZKQWaQ/preview")],
    },
    {
        "slug": "micropython",
        "title": "First-Year Engineering MicroPython Curriculum",
        "short": "A 70-page instruction booklet that taught 850+ first-year engineers to use Raspberry Pi Picos, and moved the department off C++.",
        "date": "July to August 2025",
        "org": "Northeastern University FYELIC, co-op",
        "role": "Wrote the content, made the wiring diagrams, edited and wrote the code",
        "tools": "MicroPython, Raspberry Pi Pico, Canva, GitHub",
        "tags": ["Teaching", "Electronics"],
        "tint": "blush",
        "key": ("Students taught", "850+"),
        "card_img": "micropython/cover.jpg",
        "card_alt": "Cover of the Raspberry Pi Pico Instruction Booklet",
        "featured": True,
        "sections": [
            ("The task", """<p>As the co-op at Northeastern University's First-Year Engineering Learning and Innovation Center (FYELIC), my largest project was a booklet that teaches first-year engineering students to use their Raspberry Pi Pico microcontrollers with MicroPython.</p>"""),
            ("What I did", """<ul>
<li>Wrote all of the content and created the wiring diagrams.</li>
<li>Edited existing code or wrote my own for the FYELIC GitHub repository.</li>
<li>Built the booklet in Canva instead of InDesign, at my supervisor's request, so staff could edit it easily after my co-op ended.</li>
<li>Worked with professors and student-workers to help the department move away from C++.</li>
</ul>"""),
            ("Result", """<p>A 70-page booklet used by 850+ first-year engineering students, with a matching code repository, and a curriculum that others could keep updating after I left.</p>"""),
        ],
        "gallery_title": "",
        "gallery": [
            ("micropython/cover.jpg", "Cover of the Raspberry Pi Pico Instruction Booklet for Northeastern University First-Year Engineering.", "The booklet cover."),
        ],
        "links": [
            ("Python code on GitHub", "https://github.com/fyelic/fyelic-micropython"),
            ("Open booklet in Canva", "https://www.canva.com/design/DAGuj1NZNaI/WFNQ2i9lViLLL6R9MrQAuw/view"),
        ],
        "embed_title": "Read the booklet",
        "embeds": [
            {"kind": "canva", "src": "https://www.canva.com/design/DAGuj1NZNaI/WFNQ2i9lViLLL6R9MrQAuw/view?embed", "title": "Raspberry Pi Pico Instruction Booklet, embedded from Canva"},
        ],
    },
    {
        "slug": "multiboard",
        "title": "Multiboard Makerspace Renovation",
        "short": "A modular wall organization system that turned a crowded tool wall into a clear, easy-to-use display, then spread to four more spaces.",
        "date": "August 2025 to present",
        "org": "Northeastern University FYELIC",
        "role": "Designed custom brackets and holders",
        "tools": "OnShape, Shapr3D, 3D printing",
        "tags": ["Makerspace", "Design"],
        "tint": "mint",
        "key": ("Spaces upgraded", "5"),
        "card_img": "multiboard/after.jpg",
        "card_alt": "A tool wall organized on a black Multiboard panel",
        "featured": False,
        "sections": [
            ("The problem", """<p>At FYELIC, the makerspace where I had my first co-op, a large influx of students meant we needed to use our tight space better. My supervisor found Multiboard, a mostly open-source modular wall system that adds octagonal cutouts to the traditional pegboard, which allows far more customization.</p>"""),
            ("What happened", """<p>We started with one Multiboard to show students which tools they could check out. After the system's success, we expanded it to four more places: the Academic Support Space, Design Space, Makerspace, and Administrative Office. Each had its own purpose, and some needed custom brackets, which I designed in OnShape or Shapr3D depending on the complexity of the piece.</p>"""),
        ],
        "gallery_title": "Before and after",
        "gallery": [
            ("multiboard/before.jpg", "A teal pegboard wall with hand tools hung on it.", "The tool board before renovations."),
            ("multiboard/after.jpg", "A black Multiboard wall with tools in custom holders.", "The tool board after renovations."),
            ("multiboard/holster-drawing.jpg", "A technical drawing of an iPhone 7 Plus holster for Multiboard.", "Custom OnShape model for an iPhone 7+ holster."),
        ],
        "links": [],
    },
    {
        "slug": "wire-organizer",
        "title": "Grab & Go Wire Organizer",
        "short": "Five prototypes to fix \"jumper wire spaghetti\": a stackable organizer that students can grab a bundle of wires from.",
        "date": "August 2025, revised November 2025",
        "org": "Northeastern University FYELIC",
        "role": "Redesigned, modeled, prototyped, and tested",
        "tools": "OnShape, 3D printing, laser cutting",
        "tags": ["Makerspace", "Mechanical"],
        "tint": "sun",
        "key": ("Prototypes", "5"),
        "card_img": "wire-organizer/iterations.jpg",
        "card_alt": "Five wire organizer prototypes in 3D print, MDF, and acrylic",
        "featured": False,
        "sections": [
            ("The problem", """<p>At FYELIC, \"jumper wire spaghetti\" was a common nuisance. Right after finishing the Pico booklet, I decided to fix it.</p>"""),
            ("Iterating", """<ul>
<li><strong>Start:</strong> I found a clever wire-holding design on <a href="https://www.printables.com/model/1304455-dupont-wire-organizer-minimalist-small-footprint">Printables</a> and added a horseshoe shape in OnShape so the pieces stack. Then I modeled a holder so users can grab a bundle of wires from the bottom.</li>
<li><strong>Laser cutting:</strong> The first few were 3D printed, but larger models were easier to laser cut and glue. I made a few from glued rectangles before switching to finger joints, which were much stronger.</li>
<li><strong>What I observed:</strong> In October, as students used the organizers more, the acrylic pieces did not hold together well enough.</li>
<li><strong>The fix:</strong> I remodeled the stack to be 3D printed, with dovetail joints between segments. After that, students had an easier time grabbing the organizers.</li>
</ul>
<p>I also made a tactile sign to show the names of the different wire types.</p>"""),
        ],
        "gallery_title": "Process",
        "gallery": [
            ("wire-organizer/first-prototype.jpg", "A hand holding a teal 3D printed wire holder with jumper wires.", "First 3D printed prototype."),
            ("wire-organizer/stack.jpg", "A tall stack of organizer segments with jumper wires hanging from the bottom.", "The stacked organizer in use."),
            ("wire-organizer/iterations.jpg", "Five prototypes labeled in order: 3D print, 3D print, MDF laser cut, MDF laser cut, and acrylic.", "Iteration process: from 3D print to MDF to the final acrylic version."),
            ("wire-organizer/sign.jpg", "A white 3D printed sign reading Wire Types, holding labeled connector examples.", "The wire types sign."),
        ],
        "links": [],
    },
    {
        "slug": "macropad",
        "title": "Macropads: Physical Keyboard Add-Ons",
        "short": "A six-key shortcut pad that stops new makerspace staff from forgetting the one button that matters.",
        "date": "September 2025",
        "org": "Northeastern University FYELIC",
        "role": "Soldered, programmed, and documented",
        "tools": "Raspberry Pi Pico, CircuitPython, soldering, 3D printing (multi-color AMS)",
        "tags": ["Electronics", "Makerspace"],
        "tint": "sky",
        "key": ("Keys", "6"),
        "card_img": "macropad/final.jpg",
        "card_alt": "A white six-key macropad with icon keycaps",
        "featured": False,
        "sections": [
            ("The problem", """<p>New makerspace employees routinely forgot to press vital buttons when operating the laser cutters and 3D printers, such as "Delete Duplicates" for the former and "Place on Face" for the latter.</p>"""),
            ("The solution", """<p>I soldered Cherry MX-compatible keyboard switches into a 3D printed keypad case and connected them to a Raspberry Pi Pico microcontroller. I wrote CircuitPython code that makes the keypad type commands on behalf of the computer's keyboard, and changed hotkey controls within the software where needed.</p>
<p>I also wrote documentation so the pad can be maintained, or rebuilt, when I am not available.</p>"""),
        ],
        "gallery_title": "Versions",
        "gallery": [
            ("macropad/v1.jpg", "The first macropad with plain white keycaps labeled with letters.", "Version 1 with basic keycaps."),
            ("macropad/final.jpg", "The final macropad with printed icon keycaps.", "Final version with keycaps printed using an AMS multi-color system."),
            ("macropad/internals.jpg", "The open macropad case with wires and a Raspberry Pi Pico.", "Internal wiring and soldering of the keys and the Raspberry Pi Pico."),
        ],
        "links": [],
        "embed_title": "Documentation",
        "embeds": [
            {"kind": "pdf", "src": "assets/docs/macropad-guide.pdf", "title": "A Guide to Creating, Maintaining, and Using Macropads (PDF, 8 pages)", "caption": "A Guide to Creating, Maintaining, and Using Macropads, last updated 9/23/25."},
        ],
    },
    {
        "slug": "signage",
        "title": "Makerspace Signage",
        "short": "Tactile, legible, sometimes silly signs that help first-years find resources and follow safety rules.",
        "date": "September to November 2025",
        "org": "Northeastern University FYELIC",
        "role": "Designed and fabricated every sign",
        "tools": "Adobe Illustrator, LightBurn, laser cutting, Cricut, Adobe Fresco",
        "tags": ["Experience Design", "Makerspace"],
        "tint": "blush",
        "key": ("Signs", "7"),
        "card_img": "signage/collage.jpg",
        "card_alt": "A collage of seven handmade makerspace signs",
        "featured": False,
        "sections": [
            ("The goal", """<p>One of my favorite parts of my co-op was building tactile, easily legible signage around the space. It was a chance to be creative while supporting FYELIC's goal of keeping the makerspace approachable and accessible for first-year students. Every sign has at least one laser cut component, in acrylic, plywood, or cardboard, designed in Adobe Illustrator or LightBurn.</p>"""),
            ("The signs", """<dl>
<dt>Project Storage</dt><dd>Few students knew FYELIC offered free project storage, because it sits at the end of a hallway many students never walk down. The sign had to be legible from the other end of the hallway. Large cardboard boxes from new filament dryers were the right size and strength, but I had to tune the laser cutter's power and speed for the material. I mimicked the rustic style of students' cardboard prototypes by peeling up layers and adding duct tape and rubber bands for color and contrast.</dd>
<dt>Waste Boards</dt><dd>First-years tend to drill, hammer, or saw into the tables. To stop this, we provide waste boards made from scrap MDF to work on top of. The sign is painted plywood, and the hooks look like geckos, because I had creative freedom and wanted the makerspace to have some personality.</dd>
<dt>Safety Glasses</dt><dd>The idea came from my Cornerstone of Engineering professor, Dr. Katy Schulte-Grahame. Many first-years did not realize safety glasses are required to enter, so the sign had to be in-your-face. A recognizable stop sign in neon pink acrylic did the job.</dd>
<dt>Makerspace</dt><dd>My favorite, inspired by the Lego logo. I recreated it in Illustrator, hoping that other Lego fans on the team would notice. It hangs above the entrance.</dd>
<dt>Resource Bins</dt><dd>Neither students nor student-workers knew about our laminated reference guides. These bins are clear acrylic with finger joints from a generator at <a href="http://festi.info/">Festi.info</a>, which I altered to add an angled opening and screw holes. Labels are Cricut vinyl, and a French cleat makes the board easy to remove from the wall.</dd>
<dt>Grab &amp; Go and Resources</dt><dd>Inspired by Nickelodeon splat iconography. I drew the splat on my iPad in Adobe Fresco, edited it in Illustrator, and cut a cardboard negative template for the letters to keep them aligned.</dd>
<dt>No Crocs</dt><dd>Students insist crocs count as safe closed-toe shoes. We use fun signage to meet them on their level. This one is acrylic over rastered plywood to give it a multidimensional feel.</dd>
</dl>"""),
        ],
        "gallery_title": "",
        "gallery": [
            ("signage/collage.jpg", "A collage of makerspace signs: Project Storage, Waste Boards, a stop sign, Makerspace, resource bins, Grab and Go, Resources, and a no-crocs sign.", "A collage of the signs."),
        ],
        "links": [],
    },
    {
        "slug": "arduino-case",
        "title": "Custom Arduino Case",
        "short": "A laser-cut case for an Arduino-compatible board, styled as a Polaroid camera.",
        "date": "February 2024",
        "org": "Northeastern University GE 1501/1502",
        "role": "Designed, modeled, laser cut, assembled, and finished",
        "tools": "AutoCAD, laser cutting, wood and acrylic",
        "tags": ["Mechanical", "Experience Design"],
        "tint": "sky",
        "key": ("Fit iterations", "Many"),
        "card_img": "arduino-case/front.jpg",
        "card_alt": "A blue case shaped like a Polaroid camera",
        "featured": False,
        "sections": [
            ("The assignment", """<p>Students had to model, assemble, and finish their own Arduino cases. The cases had to be laser cut, secure the microcontroller, and leave every port and the built-in LED accessible. We were encouraged to make them personal.</p>
<p>My inspiration came from a photography class I took in Italy the semester before, so I modeled mine after a Polaroid camera. I also got trained at Northeastern University's EXP Makerspace on the laser cutter, so I could cut the pieces myself instead of asking the student-workers to.</p>"""),
            ("From the project memo", """<blockquote><p>I reverted to the original design, re-cutting with wood of the correct thickness. The slot measurements were better aligned than other iterations, however they weren't perfect. I re-evaluated my initial measurements and found they were too small. I then changed the measurements on the most recent file and cut it out once on scrap &#8539;" MDF wood in order to double-check the design fit the way I had intended for it to be, and then cut it again from the &#8539;" plywood. After securing the wood and acrylic pieces with masking tape, I realized that the board was fully secure in the x- and y-axes, however there was a &frac14;" gap in the z-axis. I resolved this by stacking 2 additional copies atop the acrylic insert to reduce this gap as much as possible, and then fine-tuned the space by wedging small pieces of paper between the acrylic and wood. The wooden pieces were then permanently conjoined with wood glue, while the magnets fit into their assigned holes perfectly and were secured with super glue. The case was then carefully sanded, painted and accessorized to resemble a camera.</p><footer>Written February 13, 2024</footer></blockquote>"""),
        ],
        "gallery_title": "Process and finished case",
        "gallery": [
            ("arduino-case/sketch.jpg", "Whiteboard sketches of a camera-shaped case with labels for the lens, flash, and ports.", "Initial brainstorming and sketching."),
            ("arduino-case/drawing.jpg", "A laser cutting layout in AutoCAD with labeled pieces: Front, Back, Top, Bottom, and the camera lens rings.", "Final AutoCAD drawing."),
            ("arduino-case/first-version.jpg", "A wooden first prototype of the case with limited ports.", "First physical product, with limited ports."),
            ("arduino-case/pre-finish.jpg", "A taped plywood case next to the lens parts with magnets.", "Final product before sanding and painting."),
            ("arduino-case/front.jpg", "The finished blue Polaroid-style camera case, seen from the front.", "Front view of the finished case."),
            ("arduino-case/back.jpg", "The back of the case, with the board visible and ports accessible.", "Back view showing the board and ports."),
            ("arduino-case/side.jpg", "The side of the finished case showing the power and USB ports.", "Side view showing the ports."),
        ],
        "links": [],
        "embed_title": "Documents",
        "embeds": [
            {"kind": "pdf", "src": "assets/docs/arduino-case-memo.pdf", "title": "Full project memorandum (PDF)", "caption": "The complete project memorandum."},
            {"kind": "pdf", "src": "assets/docs/arduino-case-drawing.pdf", "title": "Final AutoCAD drawing (PDF)", "caption": "The final AutoCAD drawing.", "short": True},
        ],
    },
]

PROJECTS.sort(key=lambda p: p["slug"] == "biobus")  # BioBus goes last

FILTERS = ["Mechanical", "Electronics", "Experience Design", "Teaching", "Makerspace"]

# ---------------------------------------------------------------- helpers
def e(s):
    return html.escape(s, quote=True)


def head(title, desc, root, extra=""):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:type" content="website">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,600;12..96,700&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{root}assets/css/style.css">
{extra}</head>
"""


def nav(root, current):
    def a(href, label, key):
        cur = ' aria-current="page"' if key == current else ""
        return f'<a href="{root}{href}"{cur}>{label}</a>'

    resume = f'<a href="{root}{RESUME}">Resume</a>' if HAS_RESUME else ""
    return f"""<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap bar">
    <a class="brand" href="{root}index.html">Caroline Vooss</a>
    <button class="menu-btn" aria-expanded="false" aria-controls="nav-links">Menu</button>
    <nav id="nav-links" class="links" aria-label="Main">
      {a("work/index.html", "Work", "work")}
      {a("about/index.html", "About", "about")}
      {a("contact/index.html", "Contact", "contact")}
      {resume}
    </nav>
  </div>
</header>
<main id="main">
"""


def footer(root):
    resume = f' <a href="{root}{RESUME}">Resume</a>' if HAS_RESUME else ""
    return f"""</main>
<footer class="site-footer">
  <div class="wrap foot">
    <div>
      <p class="foot-name">Caroline Vooss</p>
      <p>Mechanical Engineering, Northeastern University. Minor in Experience Design.</p>
    </div>
    <p class="foot-links"><a href="mailto:{EMAIL}">Email</a> <a href="{LINKEDIN}">LinkedIn</a> <a href="{GITHUB}">GitHub</a>{resume}</p>
  </div>
</footer>
<script src="{root}assets/js/main.js"></script>
</body>
</html>
"""


def card(p, root):
    tint = TINTS[p["tint"]]
    fit = p.get("card_fit", "cover")
    pos = p.get("card_pos", "center")
    tags = " &middot; ".join(e(t) for t in p["tags"])
    data_tags = e(",".join(p["tags"]))
    return f"""<li class="card" data-tags="{data_tags}">
  <a href="{root}work/{p['slug']}/index.html">
    <div class="card-img" style="background:{tint}"><img src="{root}assets/img/{p['card_img']}" alt="{e(p['card_alt'])}" loading="lazy" style="object-fit:{fit};object-position:{pos}"></div>
    <div class="card-body">
      <p class="tags">{tags}</p>
      <h3>{e(p['title'])}</h3>
      <p>{e(p['short'])}</p>
    </div>
  </a>
</li>"""


def write(path, content):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)


# ---------------------------------------------------------------- pages
def home():
    root = ""
    featured = [p for p in PROJECTS if p["featured"]]
    cards = "\n".join(card(p, root) for p in featured)
    resume_btn = f'<a class="btn btn-ghost" href="{RESUME}">View resume</a>' if HAS_RESUME else ""
    body = f"""<section class="hero">
  <div class="wrap">
    <p class="pill">Seeking my next co-op opportunity</p>
    <h1>I design and build things people <mark>enjoy using</mark>.</h1>
    <p class="lead">Mechanical Engineering student with a minor in Experience Design at Northeastern University. I like mechanisms&hellip; and anything with a story to tell.</p>
    <p class="cta"><a class="btn" href="work/index.html">See my work</a> {resume_btn}</p>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <h2>What I do</h2>
    <div class="three">
      <div class="tile t-sky"><h3>Mechanical design</h3><p>SolidWorks, FEA, DFM, and prototypes I fabricate myself.</p></div>
      <div class="tile t-mint"><h3>Prototyping and fabrication</h3><p>Laser cutting, FDM printing, CNC, MIG welding, soldering, and textiles.</p></div>
      <div class="tile t-lilac"><h3>Experience design</h3><p>Universal design, user-centered thinking, and themed entertainment.</p></div>
    </div>
  </div>
</section>

<section class="stats" aria-label="By the numbers">
  <div class="wrap stat-row">
    <div><span class="stat">850+</span><span class="stat-label">students supported per semester at FYELIC</span></div>
    <div><span class="stat">50+</span><span class="stat-label">student workers trained</span></div>
    <div><span class="stat">$14,569</span><span class="stat-label">saved by building a materials testing machine</span></div>
    <div><span class="stat">$5,000</span><span class="stat-label">in grant funding secured</span></div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head"><h2>Featured work</h2><a href="work/index.html">All projects</a></div>
    <ul class="grid">
{cards}
    </ul>
  </div>
</section>

<section class="section band">
  <div class="wrap">
    <h2>Looking for a co-op who can prototype, test, and explain it clearly? You just found them.</h2>
    <p class="cta"><a class="btn" href="mailto:{EMAIL}">{EMAIL}</a></p>
  </div>
</section>
"""
    write("index.html", head("Caroline Vooss | Mechanical Engineering & Experience Design",
                              "Northeastern University Mechanical Engineering student with a minor in Experience Design, seeking co-ops. Mechanical design, prototyping, and experience design.", root)
          + nav(root, "home") + body + footer(root))


def work():
    root = "../"
    chips = ['<button class="chip" data-filter="all" aria-pressed="true">All</button>'] + [
        f'<button class="chip" data-filter="{e(f)}" aria-pressed="false">{e(f)}</button>' for f in FILTERS]
    cards = "\n".join(card(p, root) for p in PROJECTS)
    body = f"""<section class="page-head">
  <div class="wrap">
    <h1>Work</h1>
    <p class="lead">Co-op projects, class projects, and things I built because something annoyed me.</p>
    <div class="chips" role="group" aria-label="Filter projects">
      {' '.join(chips)}
    </div>
  </div>
</section>
<section class="section tight">
  <div class="wrap">
    <ul class="grid" id="project-grid">
{cards}
    </ul>
    <p class="empty" id="empty" hidden>No projects with that tag yet.</p>
  </div>
</section>
"""
    write("work/index.html", head("Work | Caroline Vooss", "Projects by Caroline Vooss: mechanical design, electronics, makerspace, and experience design.", root)
          + nav(root, "work") + body + footer(root))


def project(p, i):
    root = "../../"
    tint = TINTS[p["tint"]]
    secs = "\n".join(f'<section class="prose"><h2>{e(h)}</h2>\n{c}\n</section>' for h, c in p["sections"])
    gal = ""
    galleries = p.get("galleries") or [(p["gallery_title"], p["gallery"])]
    for g_title, items in galleries:
        if not items:
            continue
        figs = "\n".join(
            f'<figure><img src="{root}assets/img/{src}" alt="{e(alt)}" loading="lazy"><figcaption>{e(cap)}</figcaption></figure>'
            for src, alt, cap in items)
        title = f'<h2>{e(g_title)}</h2>' if g_title else ""
        gal += f'<section class="gallery">{title}<div class="gal-grid">{figs}</div></section>\n'
    vid = ""
    if p.get("videos"):
        vs = "\n".join(
            f'<figure><video controls muted playsinline preload="metadata" poster="{root}assets/video/{n}.jpg" aria-label="{e(c)}">'
            f'<source src="{root}assets/video/{n}.mp4" type="video/mp4"></video><figcaption>{e(c)}</figcaption></figure>'
            for n, c in p["videos"])
        vid = f'<section class="gallery videos"><h2>{e(p.get("videos_title", "Video"))}</h2><div class="gal-grid">{vs}</div></section>'
    emb = ""
    if p.get("embeds"):
        parts = []
        for m in p["embeds"]:
            if m["kind"] == "canva":
                parts.append(f'<div class="embed"><iframe src="{e(m["src"])}" title="{e(m["title"])}" loading="lazy" allowfullscreen></iframe></div>')
            else:
                href = f'{root}{m["src"]}'
                cls = "embed pdf short" if m.get("short") else "embed pdf"
                parts.append(f'<div class="{cls}"><iframe src="{href}#view=FitH" title="{e(m["title"])}" loading="lazy"></iframe>'
                             f'<p class="embed-cap">{e(m.get("caption", ""))} <a href="{href}">Open the PDF</a></p></div>')
        emb = f'<section class="embeds"><h2>{e(p.get("embed_title", "Documents"))}</h2>' + "\n".join(parts) + "</section>"
    links = ""
    if p["links"]:
        links = '<p class="cta">' + " ".join(f'<a class="btn btn-ghost" href="{e(u)}">{e(t)}</a>' for t, u in p["links"]) + "</p>"
    key_l, key_v = p["key"]
    nxt = PROJECTS[(i + 1) % len(PROJECTS)]
    tags = " &middot; ".join(e(t) for t in p["tags"])
    body = f"""<section class="page-head" style="background:{tint}">
  <div class="wrap">
    <p class="crumb"><a href="{root}work/index.html">&larr; All work</a></p>
    <p class="tags">{tags}</p>
    <h1>{e(p['title'])}</h1>
    <p class="lead">{e(p['short'])}</p>
  </div>
</section>
<div class="wrap">
  <dl class="titleblock">
    <div><dt>Date</dt><dd>{e(p['date'])}</dd></div>
    <div><dt>Context</dt><dd>{e(p['org'])}</dd></div>
    <div><dt>Role</dt><dd>{e(p['role'])}</dd></div>
    <div><dt>Tools</dt><dd>{e(p['tools'])}</dd></div>
    <div class="key"><dt>{e(key_l)}</dt><dd>{e(key_v)}</dd></div>
  </dl>
  <div class="project-body">
{secs}
{links}
  </div>
{emb}
{vid}
{gal}
  <nav class="next" aria-label="Next project"><a href="{root}work/{nxt['slug']}/index.html"><span>Next project</span>{e(nxt['title'])} &rarr;</a></nav>
</div>
"""
    write(f"work/{p['slug']}/index.html",
          head(f"{p['title']} | Caroline Vooss", p["short"], root) + nav(root, "work") + body + footer(root))


def about():
    root = "../"
    resume_btn = f'<a class="btn btn-ghost" href="{root}{RESUME}">View resume</a>' if HAS_RESUME else ""
    body = f"""<section class="page-head">
  <div class="wrap">
    <h1>Hi, I'm Caroline.</h1>
    <p class="lead">I'm a Mechanical Engineering student at Northeastern University, with a minor in Experience Design. I like making helpful things people enjoy using.</p>
  </div>
</section>
<section class="section tight">
  <div class="wrap two">
    <div class="prose">
      <h2>My story</h2>
      <p>At Cuisinart, I worked with the industrial design and marketing teams to redesign electric cookware, and built a tailored materials testing machine for the team and other offices, which would normally cost $15,000+, for $431, just 3% of the commercial product cost.</p>
      <p>At Northeastern University's First-Year Engineering Makerspace (FYELIC), I help over 850 students each semester, train dozens of student-workers, and have worked with professors to redesign portions of the first-year engineering curriculum.</p>
      <p>I'm drawn to universal design and themed entertainment, where Mechanical Engineering meets playful and functional design. As a member of NU TPEC, I contribute to the building of a 1:50 scale themed ride to be entered in a competition held at Hersheypark. I also co-captain the NU championship-winning women's water polo club.</p>
      <p class="cta"><a class="btn" href="{root}contact/index.html">Get in touch</a> {resume_btn}</p>
    </div>
    <aside class="facts">
      <h2>Education</h2>
      <p><strong>Northeastern University</strong><br>B.S. Mechanical Engineering, Minor in Experience Design<br>Expected Spring 2028 &middot; GPA 3.7</p>
      <p class="small">Coursework: Dynamics, FEA, Control Systems, Electrical Engineering, Heat Transfer, Fluid Mechanics</p>
      <h2>Recognition</h2>
      <ul>
        <li>University-wide Student-Worker of the Year</li>
        <li>Dean's Award for Meritorious Service</li>
        <li>Dean's List</li>
        <li>CWPA Outstanding Scholar-Athlete</li>
        <li>Pi Tau Sigma Honors Society</li>
      </ul>
    </aside>
  </div>
</section>
<section class="section tight">
  <div class="wrap">
    <h2>Experience</h2>
    <ol class="timeline">
      <li><span class="when">Jun to Dec 2026</span><div><h3>Product Design Co-op, Cuisinart (Conair)</h3><p>Advanced Concepts Engineering. Supported Coffee, Cooking, and Food-Prep teams with ideation, proof-of-concept builds, and DFM/FEA. Worked with Marketing and Industrial Design on electric cookware, tested appliance prototypes and new technologies, and worked with overseas manufacturing teams. Built <a href="{root}work/chuck/index.html">CHUCK</a>.</p></div></li>
      <li><span class="when">Jan 2026 to present</span><div><h3>Lead Red Vest, Northeastern University FYELIC</h3><p>Run and facilitate first-year engineering workspace projects. Sept 2024 to Apr 2025 as a Red Vest: tutor and intermediary for students using machinery and software, supporting 850+ students per semester.</p></div></li>
      <li><span class="when">Jul to Dec 2025</span><div><h3>Co-op Technical Specialist, NU College of Engineering</h3><p>Trained 50+ student workers, moved the department to MicroPython and Raspberry Pi Picos, applied universal design to improve accessibility, and maintained makerspace tools. Won the university-wide Student-Worker of the Year award.</p></div></li>
      <li><span class="when">Oct 2025 to present</span><div><h3>First-Year Engineering Sustainability Initiative</h3><p>Helped secure $5,000 in university grant funding, and assembled 3D printers, plastic shredders, and filament extruders to turn plastic waste into reusable material.</p></div></li>
    </ol>
  </div>
</section>
<section class="section tight">
  <div class="wrap">
    <h2>Skills</h2>
    <div class="skills">
      <div><h3>Software</h3><p>SolidWorks, OnShape, Shapr3D, AutoCAD, Python, C++, MATLAB, RP2040 and Arduino, Adobe Suite, Canva</p></div>
      <div><h3>Mechanical</h3><p>Laser cutting, FDM 3D printing, CNC Tormach, MIG welding, woodworking, soldering and electronics, maintenance</p></div>
      <div><h3>Design</h3><p>Sewing and embroidery, heat press, vinyl cutting, RISO printing, jewelry bench</p></div>
      <div><h3>Interests</h3><p>Universal design, themed entertainment, 3D printers and hobbyist electronics, cooking and baking</p></div>
    </div>
  </div>
</section>
"""
    write("about/index.html", head("About | Caroline Vooss", "Caroline Vooss: Mechanical Engineering and experience design student at Northeastern University. Education, experience, and skills.", root)
          + nav(root, "about") + body + footer(root))


def contact():
    root = "../"
    resume = f'<li><a href="{root}{RESUME}">Resume (PDF)</a></li>' if HAS_RESUME else ""
    body = f"""<section class="page-head">
  <div class="wrap">
    <h1>Let's talk about co-ops.</h1>
    <p class="lead">Email is best. I'm happy to share more about any project here.</p>
    <p class="cta"><a class="btn" href="mailto:{EMAIL}">{EMAIL}</a></p>
  </div>
</section>
<section class="section tight">
  <div class="wrap">
    <ul class="contact-list">
      <li><a href="{LINKEDIN}">LinkedIn</a></li>
      <li><a href="{GITHUB}">GitHub</a></li>
      {resume}
    </ul>
  </div>
</section>
"""
    write("contact/index.html", head("Contact | Caroline Vooss", "Contact Caroline Vooss about co-op opportunities.", root)
          + nav(root, "contact") + body + footer(root))


def main():
    home()
    work()
    about()
    contact()
    for i, p in enumerate(PROJECTS):
        project(p, i)
    print("Built", 4 + len(PROJECTS), "pages. Resume link:", "on" if HAS_RESUME else "off (add assets/Caroline-Vooss-Resume.pdf, then rerun)")


if __name__ == "__main__":
    main()
