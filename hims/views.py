from django.shortcuts import render, redirect
from .forms import BasicDetailsForm, ContactHospitalForm, PatientHistoryForm
from .models import Patient


def patient_wizard(request, step=1):

    if 'patient_data' not in request.session:
        request.session['patient_data'] = {}

    form_steps = {
        1: BasicDetailsForm,
        2: ContactHospitalForm,
        3: PatientHistoryForm
    }

    titles = {
        1: "Basic Details",
        2: "Contact & Ward Info",
        3: "Medical History"
    }

    current_form_class = form_steps.get(step)

    if request.method == 'POST':

        form = current_form_class(request.POST)

        if form.is_valid():

            session_data = request.session['patient_data']
            session_data.update(form.cleaned_data)

            if 'date_of_birth' in session_data:
                session_data['date_of_birth'] = str(session_data['date_of_birth'])

            request.session['patient_data'] = session_data

            if step < 3:
                return redirect('patient_wizard', step=step + 1)

            else:
                Patient.objects.create(**request.session['patient_data'])

                del request.session['patient_data']

                return render(request, 'hims/success.html')

    else:
        form = current_form_class(
            initial=request.session.get('patient_data', {})
        )

    return render(request, 'hims/wizard.html', {
        'form': form,
        'step': step,
        'title': titles[step]
    })