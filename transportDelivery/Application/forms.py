from django import forms 
from .models import Client , Chauffeur , Vehicule , Destination , Type_service ,Tarification , Tournee , Expedition , Reclamation , Tracking , Incident , Facture

class ClientForm(forms.ModelForm):
  class Meta:
    model = Client
    fields = ['cl_nom','cl_prenom','cl_mail','cl_phone','cl_address','cl_solde']

    labels = {
      'cl_nom': 'client family name :' ,
      'cl_prenom':'client first name :' , 
      'cl_mail':'client mail :' , 
      'cl_phone':'client phone :' , 
      'cl_address':'client address :' , 
      'cl_solde':'client solde :' 
    }
    widgets ={ 
        'cl_address':forms.Textarea (attrs={'rows': 4})
     }
    

class ChauffeurForm(forms.ModelForm):
  class Meta:
    model = Chauffeur
    fields = ['ch_nom', 'ch_prenom', 'permis_num', 'disponibilité']

    labels = {
      'ch_nom': 'Chauffeur Family Name:',
      'ch_prenom': 'Chauffeur First Name:',
      'permis_num': 'License Number:',
      'disponibilité': 'Availability:',
    }


class VehiculeForm(forms.ModelForm):
  class Meta:
    model = Vehicule
    fields = ['matricule', 'status']
    labels = {
      'matricule': 'Matricule of the car',
      'status': 'Status:',
    }

class DestinationForm(forms.ModelForm):
  class Meta:
    model = Destination
    fields = ['ville', 'pays', 'zone_geo', 'tarif_base']
    labels = {
      'ville': 'City:',
      'pays': 'Country:',
      'zone_geo': 'Geographical Zon:',
      'tarif': 'Tarif:',
    }


class TypeServiceForm(forms.ModelForm):
  class Meta:
    model = Type_service

    fields = ['service_nom', 'parametre']
    labels = {
      'service_nom': 'Service Name:',
      'parametre': 'Parameter:',
    }
    

class TarificationForm(forms.ModelForm):
  class Meta:
    model = Tarification
    fields = ['destination','type_service', 'tarif_poids', 'tarif_volume']
    labels = {
      'type_service': 'Type of Service:',
      'tarif_poids': 'Tariff by Weight:',
      'tarif_volume': 'Tariff by Volume:',
    }

class TourneeForm(forms.ModelForm):
  class Meta:
    model = Tournee
    fields = [ 'vehicule', 'chauffeur','kiometrage', 'consommation']
    labels = {
      'vehicule': 'Vehicle:',
      'chauffeur': 'Chauffeur:',
      'kiometrage': 'Kilometrage:',
      'consommation': 'Consumption:',
      
    }

class ExpeditionForm(forms.ModelForm):
  class Meta:
    model = Expedition
    fields = ['client', 'destination', 'type_service', 'tournee', 'exp_poids', 'exp_volume', 'description', 'statut']
    labels = {
      'client': 'Client:',
      'destination': 'Destination:',
      'type_service': 'Type of Service:',
      'tournee': 'Tournee:',
      'exp_poids': 'Weight (kg):',
      'exp_volume': 'Volume (m³):',
      'description': 'Description:',
      'statut': 'Status:',
    }
    widgets = {
        'description': forms.Textarea(attrs={'rows': 4}) #hadi ta3 la taill brk 
    }


class factureForm(forms.ModelForm):
  class Meta:
    model = Facture
    fields = ['client', 'expedition' ,'statut_paiment','montant_paye']
    labels = {
      'client': 'Client:',
      'expedition': 'Expedition:',
      'montant_paye': 'Montant Payé:',
      'statut_paiment': 'Payment Status:',
    }



class trackingForm(forms.ModelForm):
  class Meta:
    model = Tracking
    fields = ['expedition', 'statut_tracking', 'lieu_tracking', 'commentaire']
    labels = {
      'expedition': 'Expedition:',
      'statut_tracking': 'Tracking Status:',
      'lieu_tracking': 'Tracking Location:',
      'commentaire': 'Comment:',
    }
    widgets = {
        'commentaire': forms.Textarea(attrs={'rows': 4})
    }

class incidentForm(forms.ModelForm):
  class Meta:
    model = Incident
    fields = ['expedition', 'tournee', 'type_inc', 'description_inc']
    labels = {
      'expedition': 'Expedition:',
      'tournee': 'Tournee:',
      'type_inc': 'Incident Type:',
      'description_inc': 'Incident Description:',
    }
    widgets = {
        'description_inc': forms.Textarea(attrs={'rows': 4})
    }


class reclamationForm(forms.ModelForm):
  class Meta:
    model = Reclamation
    fields = ['expedition', 'nature_reclamation', 'etat_traiatement']
    labels = {
      'expedition': 'Expedition:',
      'nature_reclamation': 'Nature of Reclamation:',
      'etat_traiatement': 'Treatment Status:',
    }
    widgets = {
        'nature_reclamation': forms.Textarea(attrs={'rows': 4})
    }





