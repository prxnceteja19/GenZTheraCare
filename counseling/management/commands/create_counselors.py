from django.core.management.base import BaseCommand
from counseling.models import Counselor


class Command(BaseCommand):
    help = 'Creates demo counselors if none exist'

    def handle(self, *args, **options):
        if Counselor.objects.exists():
            self.stdout.write(self.style.WARNING('Counselors already exist, skipping...'))
            return

        counselors = [
            {
                'name': 'Dr. Sarah Johnson',
                'specialization': 'anxiety',
                'experience_years': 12,
                'email': 'sarah.johnson@genztheracare.com',
                'availability': 'Mon-Fri: 9AM - 5PM',
                'bio': 'Specialized in anxiety and stress management for college students. Uses cognitive-behavioral therapy techniques.',
            },
            {
                'name': 'Dr. Michael Chen',
                'specialization': 'depression',
                'experience_years': 15,
                'email': 'michael.chen@genztheracare.com',
                'availability': 'Mon-Thu: 10AM - 6PM',
                'bio': 'Expert in depression and mood disorders. Passionate about helping students find their path to wellness.',
            },
            {
                'name': 'Dr. Emily Rodriguez',
                'specialization': 'relationships',
                'experience_years': 8,
                'email': 'emily.rodriguez@genztheracare.com',
                'availability': 'Tue-Sat: 11AM - 7PM',
                'bio': 'Focused on interpersonal relationships and communication. Helps students navigate friendships and romantic relationships.',
            },
            {
                'name': 'Dr. James Williams',
                'specialization': 'academic',
                'experience_years': 10,
                'email': 'james.williams@genztheracare.com',
                'availability': 'Mon-Fri: 8AM - 4PM',
                'bio': 'Specializes in academic stress and performance anxiety. Helps students develop healthy study habits.',
            },
            {
                'name': 'Dr. Lisa Thompson',
                'specialization': 'trauma',
                'experience_years': 20,
                'email': 'lisa.thompson@genztheracare.com',
                'availability': 'Wed-Sun: 12PM - 8PM',
                'bio': 'Expert in trauma recovery and PTSD. Provides a safe space for healing and growth.',
            },
            {
                'name': 'Dr. Robert Martinez',
                'specialization': 'general',
                'experience_years': 5,
                'email': 'robert.martinez@genztheracare.com',
                'availability': 'Mon-Sat: 9AM - 6PM',
                'bio': 'General counseling with a holistic approach. Focuses on overall well-being and life balance.',
            },
        ]

        for data in counselors:
            Counselor.objects.create(**data)

        self.stdout.write(self.style.SUCCESS(f'Successfully created {len(counselors)} demo counselors'))
