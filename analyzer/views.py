from django.shortcuts import render
from .forms import ResumeForm
import PyPDF2


def home(request):
    form = ResumeForm()

    if request.method == 'POST':
        form = ResumeForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()

            pdf_file = request.FILES['file']
            reader = PyPDF2.PdfReader(pdf_file)

            text = ""

            for page in reader.pages:
                extracted = page.extract_text()

                if extracted:
                    text += extracted

            skills = [
                'python',
                'java',
                'django',
                'sql',
                'html',
                'css',
                'javascript'
            ]

            found_skills = []

            lower_text = text.lower()

            for skill in skills:
                if skill in lower_text:
                    found_skills.append(skill)
            score = round(
                (len(found_skills) / len(skills)) * 100,
                2
            )

            # Missing Skills
            missing_skills = []

            for skill in skills:
                if skill not in found_skills:
                    missing_skills.append(skill)
            if score >= 80:
                feedback = "Excellent Resume"
            elif score >= 60:
                feedback = "Good Resume. Add more skills."
            else:
                feedback = "Needs Improvement"
            if score >= 80:
                strength = "Strong Resume"
            elif score >= 60:
                strength = "Average Resume"
            else:
                strength = "Weak Resume"
            ats_score = score
            suggestions = []

            if 'python' not in found_skills:
                suggestions.append("Add Python skills")

            if 'django' not in found_skills:
                suggestions.append("Add Django projects")

            if 'sql' not in found_skills:
                suggestions.append("Add SQL experience")

            if len(found_skills) >= 5:
                suggestions.append(
                    "Resume contains good technical skills"
                )
            skill_count = len(found_skills)

            return render(request, 'result.html', {
                'text': text,
                'skills': found_skills,
                'score': score,
                'missing_skills': missing_skills,
                'feedback': feedback,
                'skill_count': skill_count,
                'strength': strength,
                'ats_score': ats_score,
                'suggestions': suggestions
            })

    return render(request, 'home.html', {'form': form})