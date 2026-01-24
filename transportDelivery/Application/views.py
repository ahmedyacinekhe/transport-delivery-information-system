from django.shortcuts import render
from django.urls import reverse_lazy
from .models import Client , Chauffeur , Vehicule , Destination ,Type_service , Tarification , Tournee , Expedition , Reclamation , Facture, Incident , Tracking
from .forms import ClientForm ,ChauffeurForm , VehiculeForm , DestinationForm , TypeServiceForm ,TarificationForm , TourneeForm , ExpeditionForm , factureForm ,incidentForm,trackingForm , reclamationForm
from django.views.generic import ListView , DetailView , CreateView , UpdateView ,DeleteView, TemplateView
from django.db.models import Count, Sum
from django.db.models.functions import TruncMonth
from django.utils import timezone
from datetime import timedelta
from django.db.models import Q 
from django.http import HttpResponse
import csv 
from django.contrib.auth.mixins import LoginRequiredMixin




# Create your views here.


class ClientListView( LoginRequiredMixin, ListView):
  model= Client
  template_name = 'gestion_base/Clientlist.html'
  context_object_name ='clients'
  # la finction ta3 serach (we use the same logic for each model we wanna search in it) ; 
  def get_queryset(self):
        queryset = super().get_queryset()
        query = self.request.GET.get('q') # Get the search term from the URL
        if query:
            # Filters by name, email, or phone (case-insensitive)
            queryset = queryset.filter(
                Q(cl_nom__icontains=query) | 
                Q(cl_mail__icontains=query) | 
                Q(cl_phone__icontains=query)
            )
        return queryset
  

## /////////////////////////////imprimer csv ///////////////////////////////////////////////
def export_clients_csv(request):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="clients.csv"'


  
    writer = csv.writer(response)
    writer.writerow(['sep=,'])
    writer.writerow(['Nom', 'Email', 'Telephone', 'Adresse', 'Solde'])

    clients = Client.objects.all()

    for client in clients:
        writer.writerow([client.cl_nom, client.cl_mail, client.cl_phone, client.cl_address, client.cl_solde])

    return response

def export_chauffeurs_csv(request):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="chauffeurs.csv"'

    writer = csv.writer(response)
    writer.writerow(['Nom', 'Prenom', 'Numero Permis', 'Disponible'])

    chauffeurs = Chauffeur.objects.all()

    for chauffeur in chauffeurs:
        writer.writerow([
            chauffeur.ch_nom, 
            chauffeur.ch_prenom, 
            chauffeur.permis_num, 
            "Oui" if chauffeur.disponibilité else "Non"
        ])

    return response


def export_vehicules_csv(request):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="vehicules.csv"'

    writer = csv.writer(response)
    writer.writerow(['Matricule', 'Statut'])

    vehicules = Vehicule.objects.all()

    for vehicule in vehicules:
        writer.writerow([
            vehicule.matricule, 
            vehicule.get_status_display()
        ])

    return response


def export_destinations_csv(request):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="destinations.csv"'

    writer = csv.writer(response)
    writer.writerow(['Ville', "|" , 'Pays', "|" , 'Zone Geographique', "|" , 'Tarif', "|" ,])

    destinations = Destination.objects.all()

    for destination in destinations:
        writer.writerow([
            destination.ville, "|" ,
            destination.pays, "|" ,
            destination.zone_geo, "|" ,
            destination.tarif , "|" 
        ])

    return response


def export_tournees_csv(request):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="tournees.csv"'

    writer = csv.writer(response)
    writer.writerow(['Date', 'Vehicule', 'Chauffeur', 'Kilometrage', 'Consommation'])

    # .select_related permet d'optimiser la requête en récupérant les infos liées
    tournees = Tournee.objects.select_related('vehicule', 'chauffeur').all()

    for tournee in tournees:
        writer.writerow([
            tournee.date_tournee.strftime('%Y-%m-%d %H:%M'),
            tournee.vehicule.matricule if tournee.vehicule else "N/A",
            f"{tournee.chauffeur.ch_nom} {tournee.chauffeur.ch_prenom}" if tournee.chauffeur else "N/A",
            tournee.kiometrage,
            tournee.consommation if tournee.consommation else "0"
        ])

    return response

def export_expeditions_csv(request):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="journal_expeditions.csv"'

    writer = csv.writer(response)
    # En-têtes incluant les informations liées
    writer.writerow([
        'ID', 'Date', 'Client', 'Destination', 'Service', 
        'Poids (kg)', 'Volume (m3)', 'Montant Total', 'Statut'
    ])

    # Optimisation avec select_related pour éviter les requêtes multiples en boucle
    expeditions = Expedition.objects.select_related(
        'client', 'destination', 'type_service'
    ).all()

    for exp in expeditions:
        writer.writerow([
            exp.id,
            exp.date_creation.strftime('%Y-%m-%d'),
            exp.client.cl_nom,
            f"{exp.destination.ville} ({exp.destination.pays})",
            exp.type_service.service_nom if exp.type_service else "N/A",
            exp.exp_poids,
            exp.exp_volume,
            exp.montant_total,
            exp.get_statut_display()
        ])

    return response


def export_factures_csv(request):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="liste_factures.csv"'

    writer = csv.writer(response)
    writer.writerow([
        'ID Facture', 'Client', 'ID Expedition', 'Date', 
        'Montant HT', 'TVA', 'Montant TTC', 'Statut Paiement'
    ])

    # select_related('expedition__client') permet de récupérer le client lié à l'expédition en une seule requête SQL
    factures = Facture.objects.select_related('expedition__client').all()

    for f in factures:
        writer.writerow([
            f.id,
            f.expedition.client.cl_nom if f.expedition else "N/A",
            f.expedition.id if f.expedition else "N/A",
            f.date_facture.strftime('%d/%m/%Y'),
            f.montant_ht,
            f.montant_tva,
            f.montant_ttc,
            f.get_statut_paiment_display()
        ])

    return response

#///////////////////////////////////////////////////////////////////////////////////////////////////////////


class ClientCreateView( LoginRequiredMixin , CreateView):
  model = Client
  form_class = ClientForm
  template_name = 'gestion_base/Clientform.html'
  success_url = reverse_lazy('client-list')


class ClientUpdateView(LoginRequiredMixin , UpdateView):
  model=Client 
  form_class = ClientForm
  template_name ='gestion_base/Clientform.html'
  success_url = reverse_lazy('client-list')

class ClientDeleteView(LoginRequiredMixin ,DeleteView):
  model = Client 
  template_name = 'gestion_base/Clientdelete.html'
  success_url = reverse_lazy('client-list')

  #=====================================================================================================================================
  #===============================================================

class ChauffeurListView(LoginRequiredMixin ,ListView):
  model= Chauffeur
  template_name = 'gestion_base/Chauffeurlist.html'
  context_object_name ='chauffeurs'

  def get_queryset(self):
        queryset = super().get_queryset()
        query = self.request.GET.get('q')
        if query:
            queryset = queryset.filter(
                Q(ch_nom__icontains=query) | 
                Q(permis_num__icontains=query)
            )
        return queryset


class ChauffeurCreateView(LoginRequiredMixin ,CreateView):
  model = Chauffeur
  form_class = ChauffeurForm
  template_name = 'gestion_base/Chauffeurform.html'
  success_url = reverse_lazy('chauffeur-list')


class ChauffeurUpdateView(LoginRequiredMixin ,UpdateView):
  model=Chauffeur 
  form_class = ChauffeurForm
  template_name ='gestion_base/Chauffeurform.html'
  success_url = reverse_lazy('chauffeur-list')

class ChauffeurDeleteView(LoginRequiredMixin ,DeleteView):
  model = Chauffeur 
  template_name = 'gestion_base/Chauffeurdelete.html'
  success_url = reverse_lazy('chauffeur-list')

  #==========================================================================================================
  #=================================================

class VehiculeListView(LoginRequiredMixin ,ListView):
  model=Vehicule
  template_name='gestion_base/vehiculelist.html'
  context_object_name = 'vehicules'

  from django.db.models import Q # Toujours importer Q pour les filtres "OU"

class VehiculeListView(LoginRequiredMixin ,ListView):
    model = Vehicule
    template_name = 'gestion_base/vehiculelist.html'
    context_object_name = 'vehicules'

    def get_queryset(self):
        # 1. On récupère la liste complète (base de départ)
        queryset = super().get_queryset()
        
        query = self.request.GET.get('q')
        
        if query:
            queryset = queryset.filter(
                Q(matricule__icontains=query) | Q(status__icontains=query)
            )
        
        return queryset

class VehiculeCreateView(LoginRequiredMixin ,CreateView):
  model = Vehicule 
  form_class = VehiculeForm
  template_name ='gestion_base/vehiculeform.html'
  success_url = reverse_lazy('vehicule-list')

class VehiculeUpdateView(LoginRequiredMixin ,UpdateView):
  model=Vehicule
  form_class = VehiculeForm
  template_name ='gestion_base/vehiculeform.html'
  success_url = reverse_lazy('vehicule-list')

class VehiculeDeleteView(LoginRequiredMixin ,DeleteView):
  model=Vehicule
  template_name = 'gestion_base/vehiculedelete.html'
  success_url = reverse_lazy ('vehicule-list')
  
  #=================================================================
  #==============================

class DestinationListView(LoginRequiredMixin ,ListView):
  model=Destination
  template_name='gestion_base/destinationlist.html'
  context_object_name = 'destinations'

  def get_queryset(self):
        queryset = super().get_queryset()
        query = self.request.GET.get('q')
        if query:
            queryset = queryset.filter(
                Q(ville__icontains=query) | 
                Q(pays__icontains=query) | 
                Q(zone_geo__icontains=query)
            )
        return queryset

class DestinationCreateView(LoginRequiredMixin ,CreateView):
  model = Destination 
  form_class = DestinationForm
  template_name ='gestion_base/destinationform.html'
  success_url = reverse_lazy('destination-list')

class DestinationUpdateView(LoginRequiredMixin ,UpdateView):
  model=Destination
  form_class = DestinationForm
  template_name ='gestion_base/destinationform.html'
  success_url = reverse_lazy('destination-list')

class DestinationDeleteView(LoginRequiredMixin ,DeleteView):
  model=Destination
  template_name = 'gestion_base/destinationdelete.html'
  success_url = reverse_lazy ('destination-list')

   #=================================================================
  #==============================

class TypelistView(LoginRequiredMixin ,ListView):
  model=Type_service
  template_name='gestion_base/typelist.html'
  context_object_name = 'type_services'

class TypeCreateView(LoginRequiredMixin ,CreateView):
  model = Type_service
  form_class = TypeServiceForm
  template_name ='gestion_base/typeform.html'
  success_url = reverse_lazy('type_service-list')

class TypeUpdateView(LoginRequiredMixin ,UpdateView):
  model=Type_service
  form_class = TypeServiceForm
  template_name ='gestion_base/typeform.html'
  success_url = reverse_lazy('type_service-list')

class TypeDeleteView(LoginRequiredMixin ,DeleteView):
  model=Type_service
  template_name = 'gestion_base/typedelete.html'
  success_url = reverse_lazy ('type_service-list')

#==================
#===================================================

class TarificationListView(LoginRequiredMixin ,ListView):
  model=Tarification
  template_name='gestion_base/tarificationlist.html'
  context_object_name = 'tarifications'

class TarificationCreateView(LoginRequiredMixin ,CreateView):
  model = Tarification
  form_class = TarificationForm
  template_name ='gestion_base/tarificationform.html'
  success_url = reverse_lazy('tarification-list')

class TarificationUpdateView(LoginRequiredMixin ,UpdateView):
  model=Tarification
  form_class = TarificationForm
  template_name ='gestion_base/tarificationform.html'
  success_url = reverse_lazy('tarification-list')

class TarificationDeleteView(LoginRequiredMixin ,DeleteView):
  model=Tarification
  template_name = 'gestion_base/tarificationdelete.html'
  success_url = reverse_lazy ('tarification-list')

  #==================
#===================================================

class TourneeListView(LoginRequiredMixin ,ListView):
  model=Tournee
  template_name='gestion_base/tourneelist.html'
  context_object_name = 'tournees'

class TourneeCreateView(LoginRequiredMixin ,CreateView):
  model = Tournee
  form_class = TourneeForm
  template_name ='gestion_base/tourneeform.html'
  success_url = reverse_lazy('tournee-list')

class TourneeUpdateView(LoginRequiredMixin ,UpdateView):
  model=Tournee
  form_class = TourneeForm
  template_name ='gestion_base/tourneeform.html'
  success_url = reverse_lazy('tournee-list')

class TourneeDeleteView(LoginRequiredMixin ,DeleteView):
  model=Tournee
  template_name = 'gestion_base/tourneedelete.html'
  success_url = reverse_lazy ('tournee-list')

  #==================
#===================================================


class ExpeditionListView(LoginRequiredMixin ,ListView):
  model=Expedition
  template_name='gestion_base/expeditionlist.html'
  context_object_name = 'expeditions'

class ExpeditionCreateView(LoginRequiredMixin ,CreateView):
  model = Expedition
  form_class = ExpeditionForm
  template_name ='gestion_base/expeditionform.html'
  success_url = reverse_lazy('expedition-list')

class ExpeditionUpdateView(LoginRequiredMixin ,UpdateView):
  model=Expedition
  form_class = ExpeditionForm
  template_name ='gestion_base/expeditionform.html'
  success_url = reverse_lazy('expedition-list')

class ExpeditionDeleteView(LoginRequiredMixin ,DeleteView):
  model=Expedition
  template_name = 'gestion_base/expeditiondelete.html'
  success_url = reverse_lazy ('expedition-list')

  #==================
#===================================================

class FactureListView(LoginRequiredMixin ,ListView):
    model = Facture
    template_name = 'gestion_base/facturelist.html' 
    context_object_name = 'factures' 
    
class FactureCreateView(LoginRequiredMixin ,CreateView):
    model = Facture
    form_class = factureForm 
    template_name = 'gestion_base/factureform.html' 
    success_url = reverse_lazy('facture-list') 

class FactureUpdateView(LoginRequiredMixin ,UpdateView):
    model = Facture
    form_class = factureForm
    template_name = 'gestion_base/factureform.html' 
    success_url = reverse_lazy('facture-list') 

class FactureDeleteView(LoginRequiredMixin ,DeleteView):
    model = Facture
    template_name = 'gestion_base/facturedelete.html' 
    success_url = reverse_lazy('facture-list')
  
#==================
#===================================================
class trackingListView(LoginRequiredMixin ,ListView):
    model = Tracking
    template_name = 'gestion_base/trackinglist.html'
    context_object_name = 'trackings'

class TrackingCreateView(LoginRequiredMixin ,CreateView):
    model = Tracking
    form_class = trackingForm
    template_name = 'gestion_base/trackingform.html'
    success_url = reverse_lazy('tracking-list')

class TrackingUpdateView(LoginRequiredMixin ,UpdateView):
    model = Tracking
    form_class = trackingForm
    template_name = 'gestion_base/trackingform.html'
    success_url = reverse_lazy('tracking-list')

class TrackingDeleteView(LoginRequiredMixin ,DeleteView):
    model = Tracking
    template_name = 'gestion_base/trackingdelete.html'
    success_url = reverse_lazy('tracking-list')
#==================
#===================================================

class IncidentListView(LoginRequiredMixin ,ListView):
    model = Incident
    template_name = 'gestion_base/incidentlist.html'
    context_object_name = 'incidents'

class IncidentCreateView(LoginRequiredMixin ,CreateView):
    model = Incident
    form_class = incidentForm
    template_name = 'gestion_base/incidentform.html'
    success_url = reverse_lazy('incident-list')

class IncidentUpdateView(LoginRequiredMixin ,UpdateView):
    model = Incident
    form_class = incidentForm
    template_name = 'gestion_base/incidentform.html'
    success_url = reverse_lazy('incident-list')

class IncidentDeleteView(LoginRequiredMixin ,DeleteView):
    model = Incident
    template_name = 'gestion_base/incidentdelete.html'
    success_url = reverse_lazy('incident-list')

#=====================================================
#====================================================

class ReclamationListView(LoginRequiredMixin ,ListView):
    model = Reclamation
    template_name = 'gestion_base/reclamationlist.html'
    context_object_name = 'reclamations'

class ReclamationCreateView(LoginRequiredMixin ,CreateView):
    model = Reclamation
    form_class = reclamationForm
    template_name = 'gestion_base/reclamationform.html'
    success_url = reverse_lazy('reclamation-list')

class ReclamationUpdateView(LoginRequiredMixin ,UpdateView):
    model = Reclamation
    form_class = reclamationForm
    template_name = 'gestion_base/reclamationform.html'
    success_url = reverse_lazy('reclamation-list')

class ReclamationDeleteView(LoginRequiredMixin ,DeleteView):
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
