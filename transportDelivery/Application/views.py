from django.shortcuts import render
from django.urls import reverse_lazy
from .models import Client , Chauffeur , Vehicule , Destination ,Type_service , Tarification , Tournee , Expedition , Reclamation , Facture, Incident , Tracking
from .forms import ClientForm ,ChauffeurForm , VehiculeForm , DestinationForm , TypeServiceForm ,TarificationForm , TourneeForm , ExpeditionForm , factureForm ,incidentForm,trackingForm , reclamationForm
from django.views.generic import ListView , DetailView , CreateView , UpdateView ,DeleteView




# Create your views here.


class ClientListView(ListView):
  model= Client
  template_name = 'gestion_base/Clientlist.html'
  context_object_name ='clients'


class ClientCreateView(CreateView):
  model = Client
  form_class = ClientForm
  template_name = 'gestion_base/Clientform.html'
  success_url = reverse_lazy('client-list')


class ClientUpdateView(UpdateView):
  model=Client 
  form_class = ClientForm
  template_name ='gestion_base/Clientform.html'
  success_url = reverse_lazy('client-list')

class ClientDeleteView(DeleteView):
  model = Client 
  template_name = 'gestion_base/Clientdelete.html'
  success_url = reverse_lazy('client-list')

  #=====================================================================================================================================
  #===============================================================

class ChauffeurListView(ListView):
  model= Chauffeur
  template_name = 'gestion_base/Chauffeurlist.html'
  context_object_name ='chauffeurs'


class ChauffeurCreateView(CreateView):
  model = Chauffeur
  form_class = ChauffeurForm
  template_name = 'gestion_base/Chauffeurform.html'
  success_url = reverse_lazy('chauffeur-list')


class ChauffeurUpdateView(UpdateView):
  model=Chauffeur 
  form_class = ChauffeurForm
  template_name ='gestion_base/Chauffeurform.html'
  success_url = reverse_lazy('chauffeur-list')

class ChauffeurDeleteView(DeleteView):
  model = Chauffeur 
  template_name = 'gestion_base/Chauffeurdelete.html'
  success_url = reverse_lazy('chauffeur-list')

  #==========================================================================================================
  #=================================================

class VehiculeListView(ListView):
  model=Vehicule
  template_name='gestion_base/vehiculelist.html'
  context_object_name = 'vehicules'

class VehiculeCreateView(CreateView):
  model = Vehicule 
  form_class = VehiculeForm
  template_name ='gestion_base/vehiculeform.html'
  success_url = reverse_lazy('vehicule-list')

class VehiculeUpdateView(UpdateView):
  model=Vehicule
  form_class = VehiculeForm
  template_name ='gestion_base/vehiculeform.html'
  success_url = reverse_lazy('vehicule-list')

class VehiculeDeleteView(DeleteView):
  model=Vehicule
  template_name = 'gestion_base/vehiculedelete.html'
  success_url = reverse_lazy ('vehicule-list')
  
  #=================================================================
  #==============================

class DestinationListView(ListView):
  model=Destination
  template_name='gestion_base/destinationlist.html'
  context_object_name = 'destinations'

class DestinationCreateView(CreateView):
  model = Destination 
  form_class = DestinationForm
  template_name ='gestion_base/destinationform.html'
  success_url = reverse_lazy('destination-list')

class DestinationUpdateView(UpdateView):
  model=Destination
  form_class = DestinationForm
  template_name ='gestion_base/destinationform.html'
  success_url = reverse_lazy('destination-list')

class DestinationDeleteView(DeleteView):
  model=Destination
  template_name = 'gestion_base/destinationdelete.html'
  success_url = reverse_lazy ('destination-list')

   #=================================================================
  #==============================

class TypelistView(ListView):
  model=Type_service
  template_name='gestion_base/typelist.html'
  context_object_name = 'type_services'

class TypeCreateView(CreateView):
  model = Type_service
  form_class = TypeServiceForm
  template_name ='gestion_base/typeform.html'
  success_url = reverse_lazy('type_service-list')

class TypeUpdateView(UpdateView):
  model=Type_service
  form_class = TypeServiceForm
  template_name ='gestion_base/typeform.html'
  success_url = reverse_lazy('type_service-list')

class TypeDeleteView(DeleteView):
  model=Type_service
  template_name = 'gestion_base/typedelete.html'
  success_url = reverse_lazy ('type_service-list')

#==================
#===================================================

class TarificationListView(ListView):
  model=Tarification
  template_name='gestion_base/tarificationlist.html'
  context_object_name = 'tarifications'

class TarificationCreateView(CreateView):
  model = Tarification
  form_class = TarificationForm
  template_name ='gestion_base/tarificationform.html'
  success_url = reverse_lazy('tarification-list')

class TarificationUpdateView(UpdateView):
  model=Tarification
  form_class = TarificationForm
  template_name ='gestion_base/tarificationform.html'
  success_url = reverse_lazy('tarification-list')

class TarificationDeleteView(DeleteView):
  model=Tarification
  template_name = 'gestion_base/tarificationdelete.html'
  success_url = reverse_lazy ('tarification-list')

  #==================
#===================================================

class TourneeListView(ListView):
  model=Tournee
  template_name='gestion_base/tourneelist.html'
  context_object_name = 'tournees'

class TourneeCreateView(CreateView):
  model = Tournee
  form_class = TourneeForm
  template_name ='gestion_base/tourneeform.html'
  success_url = reverse_lazy('tournee-list')

class TourneeUpdateView(UpdateView):
  model=Tournee
  form_class = TourneeForm
  template_name ='gestion_base/tourneeform.html'
  success_url = reverse_lazy('tournee-list')

class TourneeDeleteView(DeleteView):
  model=Tournee
  template_name = 'gestion_base/tourneedelete.html'
  success_url = reverse_lazy ('tournee-list')

  #==================
#===================================================


class ExpeditionListView(ListView):
  model=Expedition
  template_name='gestion_base/expeditionlist.html'
  context_object_name = 'expeditions'

class ExpeditionCreateView(CreateView):
  model = Expedition
  form_class = ExpeditionForm
  template_name ='gestion_base/expeditionform.html'
  success_url = reverse_lazy('expedition-list')

class ExpeditionUpdateView(UpdateView):
  model=Expedition
  form_class = ExpeditionForm
  template_name ='gestion_base/expeditionform.html'
  success_url = reverse_lazy('expedition-list')

class ExpeditionDeleteView(DeleteView):
  model=Expedition
  template_name = 'gestion_base/expeditiondelete.html'
  success_url = reverse_lazy ('expedition-list')

  #==================
#===================================================

class FactureListView(ListView):
    model = Facture
    template_name = 'gestion_base/facturelist.html' 
    context_object_name = 'factures' 
    
class FactureCreateView(CreateView):
    model = Facture
    form_class = factureForm 
    template_name = 'gestion_base/factureform.html' 
    success_url = reverse_lazy('facture-list') 

class FactureUpdateView(UpdateView):
    model = Facture
    form_class = factureForm
    template_name = 'gestion_base/factureform.html' 
    success_url = reverse_lazy('facture-list') 

class FactureDeleteView(DeleteView):
    model = Facture
    template_name = 'gestion_base/facturedelete.html' 
    success_url = reverse_lazy('facture-list')
  
#==================
#===================================================
class trackingListView(ListView):
    model = Tracking
    template_name = 'gestion_base/trackinglist.html'
    context_object_name = 'trackings'

class TrackingCreateView(CreateView):
    model = Tracking
    form_class = trackingForm
    template_name = 'gestion_base/trackingform.html'
    success_url = reverse_lazy('tracking-list')

class TrackingUpdateView(UpdateView):
    model = Tracking
    form_class = trackingForm
    template_name = 'gestion_base/trackingform.html'
    success_url = reverse_lazy('tracking-list')

class TrackingDeleteView(DeleteView):
    model = Tracking
    template_name = 'gestion_base/trackingdelete.html'
    success_url = reverse_lazy('tracking-list')
#==================
#===================================================

class IncidentListView(ListView):
    model = Incident
    template_name = 'gestion_base/incidentlist.html'
    context_object_name = 'incidents'

class IncidentCreateView(CreateView):
    model = Incident
    form_class = incidentForm
    template_name = 'gestion_base/incidentform.html'
    success_url = reverse_lazy('incident-list')

class IncidentUpdateView(UpdateView):
    model = Incident
    form_class = incidentForm
    template_name = 'gestion_base/incidentform.html'
    success_url = reverse_lazy('incident-list')

class IncidentDeleteView(DeleteView):
    model = Incident
    template_name = 'gestion_base/incidentdelete.html'
    success_url = reverse_lazy('incident-list')

#=====================================================
#====================================================

class ReclamationListView(ListView):
    model = Reclamation
    template_name = 'gestion_base/reclamationlist.html'
    context_object_name = 'reclamations'

class ReclamationCreateView(CreateView):
    model = Reclamation
    form_class = reclamationForm
    template_name = 'gestion_base/reclamationform.html'
    success_url = reverse_lazy('reclamation-list')

class ReclamationUpdateView(UpdateView):
    model = Reclamation
    form_class = reclamationForm
    template_name = 'gestion_base/reclamationform.html'
    success_url = reverse_lazy('reclamation-list')

class ReclamationDeleteView(DeleteView):
    model = Reclamation
    template_name = 'gestion_base/reclamationdelete.html'
    success_url = reverse_lazy('reclamation-list')




