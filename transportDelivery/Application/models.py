from django.db import models
from decimal import Decimal

# Create your models here.
from django.db import models

# Create your models here.
# bissmilah , first nbdaw b enum (kima f tp gl , enum = type fih des valeurs limité , par exemple (admis , ajournnee , rattrapage))

#3ndna 4 : 
class ExpeditionStatut(models.TextChoices):
    PENDING = 'pending', 'Pending'
    TRANSIT = 'transit', 'In Transit'
    DELIVERED = 'delivered', 'Delivered'
    INCIDENT = 'incident', 'Incident'

class PaiementStatut(models.TextChoices):
    PENDING = 'pending', 'Pending'
    PAID = 'paid', 'Paid'
    PARTIAL = 'partial', 'Partiellement payé'
    RETARD = 'retard', 'Retard'

class VehiculeStatut(models.TextChoices):
    AVAILABLE = 'available', 'Available'
    IN_USE = 'in_use', 'In Use'
    EN_PANNE = 'en_panne', 'En Panne'
    INCIDENT = 'incident', 'Incident'

class IncidentType(models.TextChoices):
    RETARD = 'retard', 'Retard'
    PERTE = 'perte', 'Perte'
    ENDOMMAGEMENT = 'endommagement', 'Endommagement'
    PROBLEME_TECHNIQUE = 'probleme_technique', 'Problème Technique'

class ReclamationEtat(models.TextChoices):
    EN_COURS = 'en_cours', 'En Cours'
    RESOLUE = 'resolue', 'Résolue'
    ANNULEE = 'annulee', 'Annulée'
    #-----------------------------------------------------------
#ndefiniw acteurs 

#===============================================================

class TrackingStatut(models.TextChoices):
    COLLECTE = 'collecte', 'Colis Collecté'
    ENTREPOT = 'entrepot', 'Arrivé à l\'entrepôt'
    EN_ROUTE = 'en_route', 'En cours de livraison'
    LIVRE = 'livre', 'Livré'
    RETOUR = 'retour', 'Retour à l\'expéditeur'

#===============================================================



class Client(models.Model):
  cl_nom = models.CharField(max_length=100)  
  cl_prenom = models.CharField(max_length=100) 
  cl_mail = models.EmailField(unique=True)  
  cl_phone = models.DecimalField(max_digits=12 , decimal_places=0)
  cl_address = models.CharField(max_length=200)  
  cl_solde = models.DecimalField(max_digits=10 , decimal_places=2 ,default=0.00) 
   #had la fonction n7tajoha f ga3 les classes bch f admin dash ma tjinach les noms d'attributs chiffré :
  def __str__(self):
    return f"{self.cl_nom} {self.cl_prenom}"
  def get_solde_actuel(self):  
        """Calcule le solde en temps réel (somme de tous les restes à payer)"""
        solde = Decimal('0.00')
        for facture in self.factures.all():
            solde += facture.reste_a_payer()
        return solde
 
    #********************************************************************************


class Chauffeur(models.Model):
  ch_nom = models.CharField(max_length=100) 
  ch_prenom = models.CharField(max_length=100 ) 
  permis_num = models.CharField(  max_length=100 , unique=True)  
  disponibilité = models.BooleanField(default=True) 
  def __str__(self):
    return f"{self.ch_nom} {self.ch_prenom}"
  #********************************************************************************

  

class Vehicule (models.Model):
  matricule = models.CharField(max_length=20 , unique=True)  
  status = models.CharField(max_length=100 , choices=VehiculeStatut.choices , default=VehiculeStatut.AVAILABLE )
  def __str__(self):
    return f"{self.matricule}"

#********************************************************************************


class Destination(models.Model):
  ville = models.CharField(max_length=50)  
  pays =models.CharField(max_length=50)  
  zone_geo = models.CharField(max_length=100)  
  tarif_base = models.DecimalField(max_digits=10,decimal_places=2,default=Decimal('0.00'))

  def __str__(self):
    return f"{self.ville} {self.pays}"
  #********************************************************************************


class Type_service(models.Model):
  service_nom= models.CharField(max_length=100)  
  parametre= models.CharField(max_length=500 , blank=True , null=True )

  def __str__(self):
    return f"{self.service_nom}"
  #********************************************************************************


class Tarification(models.Model) :
  destination = models.ForeignKey(Destination, on_delete=models.CASCADE, related_name="tarifications")
  type_service = models.ForeignKey(Type_service,on_delete = models.CASCADE , related_name="tarifications")
  tarif_poids =models.DecimalField(max_digits=10, decimal_places=2)  
  tarif_volume= models.DecimalField(max_digits=10, decimal_places=2) 

  def __str__(self):
    return f"{self.destination.ville} - {self.type_service.nom} : {self.tarif_poids} / {self.tarif_volume}"
  

#********************************************************************************

  #les classes verts maintenant =>
class Tournee (models.Model):
  date_tournee =models.DateTimeField(auto_now=True) 
  kiometrage = models.DecimalField(default=0 ,max_digits=10 , decimal_places=2) 
  consommation = models.DecimalField(max_digits=10, decimal_places=2 , null=True , blank= True) 

  vehicule = models.ForeignKey(Vehicule ,on_delete=models.SET_NULL , null=True , related_name='tournees') 
  chauffeur = models.ForeignKey(Chauffeur , on_delete=models.SET_NULL , null=True) 
  def __str__(self):
            return f"Tournee {self.id} - {self.date_tournee}"

#********************************************************************************

class Expedition(models.Model): 
    client = models.ForeignKey(Client , on_delete=models.CASCADE , related_name='expeditions') #demande

    destination = models.ForeignKey(Destination , on_delete=models.CASCADE , related_name="expeditions")#se deroule

    type_service = models.ForeignKey(Type_service , on_delete=models.SET_NULL , null=True)  #corrspond

    tournee = models.ForeignKey(Tournee ,on_delete=models.SET_NULL ,null=True , related_name='expeditions' ) #transporter

    
    exp_poids =models.FloatField()  
    exp_volume = models.FloatField()  
    description=models.TextField(blank=True)  
    montant_total= models.DecimalField(max_digits=10, decimal_places=2, default=Decimal('0.00'), editable=False, blank=True) 
    statut =models.CharField(max_length=100 , choices=ExpeditionStatut.choices , default =ExpeditionStatut.PENDING )  
    date_creation = models.DateTimeField(auto_now_add=True)
    def calcul_montant_total(self):
        tarif_base = self.destination.tarif_base

        
        tarification = Tarification.objects.filter(
            destination=self.destination,
            type_service=self.type_service
        ).first()  # renvoie None si rien trouvé

        if tarification:
            tarif_poids = tarification.tarif_poids
            tarif_volume = tarification.tarif_volume
        else:
            tarif_poids = Decimal('0.00')
            tarif_volume = Decimal('0.00')

        self.montant_total = tarif_base + (Decimal(self.exp_poids) * tarif_poids) + (Decimal(self.exp_volume) * tarif_volume)
    def save(self, *args, **kwargs):
        """Avant de sauvegarder, recalculer automatiquement le montant total."""
        self.calcul_montant_total()
        super().save(*args, **kwargs)
    def __str__(self):
        return f"Exp {self.id} - {self.statut}"
     
#********************************************************************************

class Facture(models.Model):
    client = models.ForeignKey(Client, on_delete=models.CASCADE, related_name='factures')
    expedition = models.ManyToManyField(Expedition, related_name="facture")
    date_facture = models.DateField(auto_now=True) 
    montant_ht = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    montant_tva = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)  
    montant_ttc = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    montant_paye = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)  
    statut_paiment = models.CharField(max_length=20, choices=PaiementStatut.choices, default=PaiementStatut.PENDING)
   
    def save(self, *args, **kwargs):
        """Sauvegarde et calcule automatiquement les montants"""
        super().save(*args, **kwargs)
        # Calcule seulement si des expéditions sont associées
        if self.expedition.exists():
            self.calcul_montant_ht()
    
    def calcul_montant_ht(self): 
        total_ht = Decimal('0.00')
        for exp in self.expedition.all():
            total_ht += exp.montant_total
        montant_tva = total_ht * Decimal('0.19')
        montant_ttc = total_ht + montant_tva

        self.montant_ht = total_ht
        self.montant_tva = montant_tva
        self.montant_ttc = montant_ttc
        self.update_statut_paiement()
        # ⚠️ Utilise update au lieu de save pour éviter une boucle infinie
        Facture.objects.filter(pk=self.pk).update(
            montant_ht=total_ht,
            montant_tva=montant_tva,
            montant_ttc=montant_ttc
        )
        return total_ht
    
    def reste_a_payer(self):
        return self.montant_ttc - self.montant_paye
 
    def update_statut_paiement(self):  
        """Met à jour le statut de paiement"""
        reste = self.reste_a_payer()
        
        if reste <= 0 and self.montant_paye > 0:
            self.statut_paiment = PaiementStatut.PAID
        elif self.montant_paye > 0:
            self.statut_paiment = PaiementStatut.PARTIAL
        else:
            self.statut_paiment = PaiementStatut.PENDING
        self.recalculer_solde_client()

    def recalculer_solde_client(self):
       solde_total = Decimal('0.00')
       for facture in self.client.factures.all():
         reste = facture.reste_a_payer()
         solde_total += reste  
    
       self.client.cl_solde = solde_total
       self.client.save()
       
    def delete(self, *args, **kwargs):  
        """Recalcule le solde du client après suppression"""
        client = self.client
        super().delete(*args, **kwargs)
        
        solde_total = Decimal('0.00')
        for facture in client.factures.all():
            solde_total += facture.reste_a_payer()
        
        client.cl_solde = solde_total
        client.save()

    def __str__(self):
        return f"Facture {self.id} - {self.client}"
#********************************************************************************


class Tracking(models.Model):
    expedition = models.ForeignKey(Expedition, on_delete=models.CASCADE, related_name='tracking_points')
    date_tracking = models.DateTimeField(auto_now=True)
    # Utilisation de l'Enum ici
    statut_tracking = models.CharField(
        max_length=20, 
        choices=TrackingStatut.choices, 
        default=TrackingStatut.COLLECTE
    )
    lieu_tracking = models.CharField(max_length=200)
    commentaire = models.TextField(blank=True, null=True)
 
    def str(self):
        return f"Track {self.id} - {self.lieu_tracking}"

#********************************************************************************

class Incident (models.Model):
 expedition = models.ForeignKey(Expedition, on_delete=models.CASCADE, null=True, blank=True, related_name='incidents')
 tournee = models.ForeignKey(Tournee, on_delete=models.CASCADE, null=True, blank=True, related_name='incidents')

 type_inc = models.CharField(  max_length=200 ,choices=IncidentType.choices)
 description_inc= models.TextField()  
 date_inc = models.DateTimeField(auto_now_add=True)

 def __str__(self):
        return f"Incident {self.type_inc} - {self.date_inc}"

#********************************************************************************
class Reclamation (models.Model): 

  expedition = models.ForeignKey(Expedition, on_delete=models.CASCADE, related_name='reclamations')


  nature_reclamation = models.CharField(max_length=200)  

  date_reclamation = models.DateField(auto_now_add=True) 
   
  etat_traiatement= models.CharField(max_length=20 , choices=ReclamationEtat.choices , default=ReclamationEtat.EN_COURS)

  def __str__(self):
        return f"Recl {self.id} - {self.nature_reclamation}"




  
