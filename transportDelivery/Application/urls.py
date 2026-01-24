# Application/urls.py

from django.urls import path
from django.contrib.auth import views as auth_views
from .views import (
    ClientListView,  ClientCreateView, ClientUpdateView, ClientDeleteView , 
    ChauffeurCreateView , ChauffeurListView , ChauffeurDeleteView ,ChauffeurUpdateView , 
    VehiculeCreateView , VehiculeListView ,VehiculeDeleteView ,VehiculeUpdateView , 
    DestinationCreateView , DestinationListView , DestinationDeleteView , DestinationUpdateView , 
    TypelistView , TypeCreateView , TypeDeleteView ,TypeUpdateView , 
    TarificationListView , TarificationCreateView , TarificationUpdateView , TarificationDeleteView , 
    TourneeListView , TourneeCreateView ,TourneeDeleteView,TourneeUpdateView , 
    ExpeditionListView ,ExpeditionCreateView , ExpeditionDeleteView , ExpeditionUpdateView ,
    FactureListView,FactureCreateView,FactureDeleteView,FactureUpdateView,
    trackingListView , TrackingCreateView,TrackingDeleteView,TrackingUpdateView ,
    IncidentDeleteView,IncidentCreateView,IncidentListView,IncidentUpdateView , 
    ReclamationCreateView , ReclamationDeleteView , ReclamationListView , ReclamationUpdateView , DashboardView , export_chauffeurs_csv , export_vehicules_csv , export_destinations_csv , export_tournees_csv , export_expeditions_csv , export_factures_csv , 
    
    export_clients_csv
)

urlpatterns = [
  #log in and log out shit 
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('', DashboardView.as_view(), name='home'),
    path('clients/', ClientListView.as_view(), name='client-list'),
    # csv links
    path('clients/export/csv/', export_clients_csv, name='export-clients-csv'),
    path('chauffeurs/export/csv/', export_chauffeurs_csv, name='export-chauffeurs-csv'),
    path('vehicules/export/csv/', export_vehicules_csv, name='export-vehicules-csv'),
    path('destinations/export/csv/', export_destinations_csv,   name='export-destinations-csv'),
    path('factures/export/csv/', export_factures_csv, name='export-factures-csv'),
    path('tournees/export/csv/', export_tournees_csv, name='export-tournees-csv'),
    path('expeditions/export/csv/', export_expeditions_csv, name='export-expeditions-csv'),
    path('clients/add/', ClientCreateView.as_view(), name='client-create'),
    
    path('clients/<int:pk>/update/', ClientUpdateView.as_view(), name='client-update'),
    

    path('clients/<int:pk>/delete/', ClientDeleteView.as_view(), name='client-delete'),
    #========================================================
    #============================

    path ('chauffeurs/',ChauffeurListView.as_view() , name='chauffeur-list'),

    path('chauffeurs/add/', ChauffeurCreateView.as_view(), name='chauffeur-create'),
    
    path('chauffeurs/<int:pk>/update/', ChauffeurUpdateView.as_view(), name='chauffeur-update'),
    

    path('chauffeurs/<int:pk>/delete/', ChauffeurDeleteView.as_view(), name='chauffeur-delete'),

    #=================================================
    #=================================================
    path ('vehicules/',VehiculeListView.as_view(),name='vehicule-list') ,
    path ('vehicules/add/' ,VehiculeCreateView.as_view() , name='vehicule-create') , 
    path ('vehicules/<int:pk>/update/' , VehiculeUpdateView.as_view(),name='vehicule-update') ,
    path ('vehicules/<int:pk>/delete/',VehiculeDeleteView.as_view(),name='vehicule-delete') ,
    
    #=======================================================
    #=================================================================
    path ('destinations/',DestinationListView.as_view() , name='destination-list') ,
    path ('destinations/add/',DestinationCreateView.as_view() ,name='destination-create') , 
    path ('destinations/<int:pk>/update/',DestinationUpdateView.as_view() , name='destination-update') , 
    path ('destinations/<int:pk>/delete/',DestinationDeleteView.as_view(),name='destination-delete') , 

    #=========================================
    #=========================================================
    path('types/',TypelistView.as_view(),name='type_service-list') , 
    path('types/add/',TypeCreateView.as_view(),name='type_service-create') , 
    path ('types/<int:pk>/update/', TypeUpdateView.as_view() , name='type_service-update') , 
    path ('types/<int:pk>/delete/' , TypeDeleteView.as_view(),name='type_service-delete') , 

#=========================================
    #=========================================================
    path ('tarifications/',TarificationListView.as_view(),name='tarification-list') , 
    path ('tarifications/add/',TarificationCreateView.as_view(),name='tarification-create') , 
    path ('tarifications/<int:pk>/update/',TarificationUpdateView.as_view(),name='tarification-update') , 
    path ('tarifications/<int:pk>/delete/',TarificationDeleteView.as_view(),name='tarification-delete') , 

    #=========================================
    #=========================================================

    path ('tournees/',TourneeListView.as_view(), name='tournee-list') , 
    path ("tournees/add/",TourneeCreateView.as_view(),name='tournee-create') , 
    path ('tournees/<int:pk>/update/',TourneeUpdateView.as_view() , name='tournee-update') , 
    path ('tournees/<int:pk>/delete/',TourneeDeleteView.as_view(),name='tournee-delete') , 

    
    #=========================================
    #=========================================================
    path('expeditions/', ExpeditionListView.as_view(), name='expedition-list'),
    path('expeditions/add/', ExpeditionCreateView.as_view(), name='expedition-create'),
    path('expeditions/<int:pk>/update/', ExpeditionUpdateView.as_view(), name='expedition-update'),
    path('expeditions/<int:pk>/delete/', ExpeditionDeleteView.as_view(), name='expedition-delete'),
 #=========================================
    #=========================================================
    path('factures/', FactureListView.as_view(), name='facture-list'),
    path('factures/add/', FactureCreateView.as_view(), name='facture-create'),
    path('factures/<int:pk>/update/', FactureUpdateView.as_view(), name='facture-update'),
    path('factures/<int:pk>/delete/', FactureDeleteView.as_view(), name='facture-delete'),

#=================================================
    #=================================================

    path('tracking/', trackingListView.as_view(), name='tracking-list'),
    path('tracking/add/', TrackingCreateView.as_view(), name='tracking-create'),
    path('tracking/<int:pk>/update/', TrackingUpdateView.as_view(), name='tracking-update'),
    path('tracking/<int:pk>/delete/', TrackingDeleteView.as_view(), name='tracking-delete'),
    #=================================================
    #=================================================
    path('incidents/', IncidentListView.as_view(), name='incident-list'),
    path('incidents/add/', IncidentCreateView.as_view(), name='incident-create'),
    path('incidents/<int:pk>/update/', IncidentUpdateView.as_view(), name='incident-update'),
    path('incidents/<int:pk>/delete/', IncidentDeleteView.as_view(), name='incident-delete'),


 #=================================================
    #=================================================
    path('reclamations/', ReclamationListView.as_view(), name='reclamation-list'),
    path('reclamations/add/', ReclamationCreateView.as_view(), name='reclamation-create'),
    path('reclamations/<int:pk>/update/', ReclamationUpdateView.as_view(), name='reclamation-update'),
    path('reclamations/<int:pk>/delete/', ReclamationDeleteView.as_view(), name='reclamation-delete'),

#==================================================
#==================================================
    path('dashboard/', DashboardView.as_view(), name='dashboard'),


]