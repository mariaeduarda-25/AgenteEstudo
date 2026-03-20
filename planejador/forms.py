from django import forms

class PlanejadorForm(forms.Form):
    # O que era st.multiselect e st.number_input
    turnos = forms.MultipleChoiceField(
        choices=[('Manhã', 'Manhã'), ('Tarde', 'Tarde'), ('Noite', 'Noite')],
        widget=forms.CheckboxSelectMultiple,
        initial=['Manhã']
    )
    horas = forms.IntegerField(label="Horas diárias", initial=4, min_value=1, max_value=16)

    # O que era a seção de Adicionar Disciplina
    nome = forms.CharField(label="Nome da Disciplina", required=False)
    data_p = forms.DateField(label="Data da Prova", widget=forms.DateInput(attrs={'type': 'date'}), required=False)
    dif = forms.IntegerField(label="Dificuldade (1-10)", min_value=1, max_value=10, initial=5)
    teve_prova = forms.ChoiceField(choices=[('Não', 'Não'), ('Sim', 'Sim')], widget=forms.RadioSelect, initial='Não')
    nota = forms.IntegerField(label="Nota (%)", min_value=0, max_value=100, initial=0, required=False)