from django.shortcuts import render
from django.urls import reverse_lazy
from .models import Client , Chauffeur , Vehicule , Destination ,Type_service , Tarification , Tournee , Expedition , Reclamation , Facture, Incident , Tracking
from .forms import ClientForm ,ChauffeurForm , VehiculeForm , DestinationForm , TypeServiceForm ,TarificationForm , TourneeForm , ExpeditionForm , factureForm ,incidentForm,trackingForm , reclamationForm
from django.views.generic import ListView , DetailView , CreateView , UpdateView ,DeleteView, TemplateView
from django.db.models import Count, Sum
from django.db.models.functions import TruncMonth
from django.utils import timezone
from datetime import timedelta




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


class DashboardView(TemplateView):
    template_name = "gestion_base/dashboard.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # --- 1. Commercial Analysis (Last 12 Months) ---
        one_year_ago = timezone.now() - timedelta(days=365)
        
        # Evolution of Expeditions & Turnover (Chiffre d'affaires)
        evolution_data = Expedition.objects.filter(date_creation__gte=one_year_ago)\
            .annotate(month=TruncMonth('date_creation'))\
            .values('month')\
            .annotate(
                total_expeditions=Count('id'),
                total_turnover=Sum('montant_total')
            ).order_by('month')

        context['months_labels'] = [data['month'].strftime('%Y-%m') for data in evolution_data]
        context['expedition_counts'] = [data['total_expeditions'] for data in evolution_data]
        context['turnover_data'] = [float(data['total_turnover']) for data in evolution_data]

        # Top Clients (by Turnover)
        top_clients = Expedition.objects.values('client__cl_nom', 'client__cl_prenom')\
            .annotate(total_spent=Sum('montant_total'))\
            .order_by('-total_spent')[:5]
        
        context['top_client_labels'] = [f"{c['client__cl_nom']} {c['client__cl_prenom']}" for c in top_clients]
        context['top_client_data'] = [float(c['total_spent']) for c in top_clients]

        # Most Requested Destinations
        top_destinations = Expedition.objects.values('destination__ville')\
            .annotate(count=Count('id'))\
            .order_by('-count')[:5]
        
        context['dest_labels'] = [d['destination__ville'] for d in top_destinations]
        context['dest_data'] = [d['count'] for d in top_destinations]

        # --- 2. Operational Analysis ---

        # Evolution of Tournees
        tournee_evolution = Tournee.objects.filter(date_tournee__gte=one_year_ago)\
            .annotate(month=TruncMonth('date_tournee'))\
            .values('month')\
            .annotate(count=Count('id'))\
            .order_by('month')
            
        context['tournee_labels'] = [t['month'].strftime('%Y-%m') for t in tournee_evolution]
        context['tournee_data'] = [t['count'] for t in tournee_evolution]

        # Delivery Success Rate
        statut_stats = Expedition.objects.values('statut').annotate(count=Count('id'))
        context['statut_labels'] = [s['statut'] for s in statut_stats]
        context['statut_data'] = [s['count'] for s in statut_stats]

        # Top Chauffeurs (Most Tournees vs Incidents)
        chauffeur_stats = Chauffeur.objects.annotate(
            tournee_count=Count('tournee'),
            incident_count=Count('tournee__incidents')
        ).order_by('-tournee_count')[:5]

        context['chauffeur_labels'] = [f"{c.ch_nom} {c.ch_prenom}" for c in chauffeur_stats]
        context['chauffeur_tours'] = [c.tournee_count for c in chauffeur_stats]
        context['chauffeur_incidents'] = [c.incident_count for c in chauffeur_stats]

        # Zones with most Incidents
        zone_incidents = Incident.objects.filter(expedition__isnull=False)\
            .values('expedition__destination__zone_geo')\
            .annotate(count=Count('id'))\
            .order_by('-count')
        
        context['zone_labels'] = [z['expedition__destination__zone_geo'] for z in zone_incidents]
        context['zone_data'] = [z['count'] for z in zone_incidents]

        return context
