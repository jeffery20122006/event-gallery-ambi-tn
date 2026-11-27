import os
import json

photos_dir = 'assets/molecular-oncology-2026'
files = sorted(os.listdir(photos_dir))

# Curated captions mapping
primary_captions = {
    'inauguration-lamp-lighting.jpg': 'Inaugural Ceremony & Traditional Lamp Lighting by Faculty Dignitaries',
    'hands-on-lab-training.jpg': 'Hands-on Practical Training Session in Molecular Diagnostic Pipetting & Preparation',
    'molecular-lab-faculty.jpg': 'Resource Persons, Faculty and Trainees at Advanced Biochemistry Research Laboratory',
    'organizing-committee.jpg': 'Organizing Committee, Academic Faculty & Esteemed Dignitaries of Thanjavur Medical College',
    'valedictory-delegates-group.jpg': 'Commemorative Valedictory Group Portrait with Workshop Delegates, Trainees and Faculty'
}

topics = [
    'Interactive Molecular Diagnostics Lecture & Clinical Deliberation',
    'Practical Hands-on Micropipetting & Sample Preparation Workshop',
    'Resource Faculty Demonstration of Genomic Analysis Protocols',
    'Postgraduate Trainees & Clinicians in Laboratory Practical Session',
    'Scientific Discussion on Biomarkers & Targeted Oncology Therapeutics',
    'Hands-on Gel Electrophoresis & PCR Workflow Demonstration',
    'Delegate Discussion on Translating Genomics into Clinical Oncology',
    'Laboratory Session on Nucleic Acid Extraction & Quantification',
    'Faculty Mentorship & Practical Guidance for Research Scholars',
    'Participants Engaging in Molecular Diagnostic Techniques',
    'Interactive Question & Answer Session with Oncology Experts',
    'Clinical Case Review & Genomic Interpretation Discussion',
    'Advanced Diagnostic Instrumentation & Equipment Demonstration',
    'Group Discussion on Molecular Oncology Protocols & Standards',
    'Postgraduate Fellows Conducting Laboratory Experiments',
    'Certificate Presentation & Participant Felicitation Ceremony',
    'Valedictory Address by Senior Faculty & Organizing Secretaries',
    'Faculty Exchange on Future Directions in Cancer Biochemistry',
    'Laboratory Mentoring on Precision Diagnostic Methodologies',
    'Research Scholars and Faculty Collaborative Discussion',
    'Scientific Poster & Academic Presentation Review Session',
    'Hands-on Skill Assessment & Practical Protocol Review',
    'Distinguished Guest Felicitation & Memento Presentation',
    'Formal Inauguration Gathering at Biochemistry Department',
    'Delegate Assembly & Academic Networking Fellowship',
    'Group Photo of Workshop Participants and Organizing Team',
    'Closing Remarks & Vote of Thanks by Department Leadership'
]

photo_items = []

# First add the 5 primary highlights
primary_files = [
    'inauguration-lamp-lighting.jpg',
    'hands-on-lab-training.jpg',
    'molecular-lab-faculty.jpg',
    'organizing-committee.jpg',
    'valedictory-delegates-group.jpg'
]

for idx, pf in enumerate(primary_files):
    if pf in files:
        photo_items.append({
            "id": f"mo-{idx+1:02d}",
            "url": f"./assets/molecular-oncology-2026/{pf}",
            "thumb": f"./assets/molecular-oncology-2026/{pf}",
            "caption": f"Molecular Oncology Workshop — {primary_captions[pf]}"
        })

# Then add the remaining gallery photos
topic_idx = 0
for f in files:
    if f not in primary_files:
        cap = topics[topic_idx % len(topics)]
        topic_idx += 1
        photo_items.append({
            "id": f"mo-{len(photo_items)+1:02d}",
            "url": f"./assets/molecular-oncology-2026/{f}",
            "thumb": f"./assets/molecular-oncology-2026/{f}",
            "caption": f"Molecular Oncology Workshop — {cap}"
        })

print(f"Generated {len(photo_items)} photo items for Molecular Oncology Workshop 2026!")

with open('assets/mo_photos.json', 'w', encoding='utf-8') as out:
    json.dump(photo_items, out, indent=2)
