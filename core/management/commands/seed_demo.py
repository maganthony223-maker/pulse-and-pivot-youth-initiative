from django.core.management.base import BaseCommand
from core.models import Program

DATA = [
    ("Check Your Vitals", "🩺", "Health awareness and check-ins that help young people understand their wellbeing.",
     "Open conversations and practical sessions on physical health, mental wellbeing, and the life choices that shape your future."),
    ("Skills Lab", "🛠️", "Hands-on training in the skills young people need to earn, lead and grow.",
     "Practical workshops in life skills, digital skills and enterprise, so every young person has something to build on."),
    ("Pivot Mentorship", "🧭", "One-to-one and group mentorship to help you choose your next move.",
     "Mentors walk alongside young people as they set goals, face setbacks and make bold changes with purpose."),
    ("Youth Voices", "📣", "Speaking up for young people and making sure their ideas are heard.",
     "Youth-led advocacy and dialogue that put young people at the table where decisions are made."),
    ("Community Action", "🤝", "Youth-led activities that give back and lead change at home.",
     "Clean-ups, outreach and service projects planned and run by young people for their communities."),
    ("Connect to Care", "💙", "Linking young people to the help and partners they need.",
     "We partner with trusted organisations to bring quality health and support services within reach."),
]

class Command(BaseCommand):
    help = "Add sample programs (edit or delete them in the admin)."
    def handle(self, *a, **k):
        for i, (t, ic, s, d) in enumerate(DATA):
            Program.objects.get_or_create(title=t, defaults={"icon": ic, "summary": s, "description": d, "order": i})
        self.stdout.write(self.style.SUCCESS("Sample programs added."))
