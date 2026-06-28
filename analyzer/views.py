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
                text += page.extract_text()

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

            return render(request, 'result.html', {
                'text': text,
                'skills': found_skills,
                'score': score,
                'missing_skills': missing_skills,
                'feedback': feedback
            })

    return render(request, 'home.html', {'form': form})