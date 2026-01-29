from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Donor, BloodInventory, Donation
from .serializers import DonorSerializer, BloodInventorySerializer, DonationSerializer
from django.utils import timezone

class DonorViewSet(viewsets.ModelViewSet):
    queryset = Donor.objects.all().order_by('-created_at')
    serializer_class = DonorSerializer
    
    @action(detail=False, methods=['get'])
    def by_blood_type(self, request):
        blood_type = request.query_params.get('blood_type')
        if blood_type:
            donors = Donor.objects.filter(blood_type=blood_type)
            serializer = self.get_serializer(donors, many=True)
            return Response(serializer.data)
        return Response({'error': 'blood_type parameter required'}, status=status.HTTP_400_BAD_REQUEST)


class BloodInventoryViewSet(viewsets.ModelViewSet):
    queryset = BloodInventory.objects.all().order_by('blood_type')
    serializer_class = BloodInventorySerializer
    lookup_field = 'blood_type'

    @action(detail=False, methods=['get'])
    def summary(self, request):
        inventories = self.get_queryset()
        total = sum(i.total_units for i in inventories)
        available = sum(i.available_units for i in inventories)
        return Response({
            'total_units': total,
            'available_units': available,
            'blood_types': BloodInventorySerializer(inventories, many=True).data
        })

    @action(detail=True, methods=['post'])
    def add_units(self, request, blood_type=None):
        inventory = self.get_object()
        units = request.data.get('units', 0)
        if units > 0:
            inventory.total_units += units
            inventory.available_units += units
            inventory.save()
            return Response(BloodInventorySerializer(inventory).data)
        return Response({'error': 'Invalid units'}, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=True, methods=['post'])
    def use_units(self, request, blood_type=None):
        inventory = self.get_object()
        units = request.data.get('units', 0)
        if units > 0 and inventory.available_units >= units:
            inventory.available_units -= units
            inventory.total_units -= units
            inventory.save()
            return Response(BloodInventorySerializer(inventory).data)
        return Response({'error': 'Insufficient units or invalid amount'}, status=status.HTTP_400_BAD_REQUEST)


class DonationViewSet(viewsets.ModelViewSet):
    queryset = Donation.objects.all().order_by('-donation_date')
    serializer_class = DonationSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        
        # Auto-update inventory
        blood_type = serializer.validated_data['blood_type']
        units = serializer.validated_data['amount_units']
        try:
            inventory = BloodInventory.objects.get(blood_type=blood_type)
            inventory.total_units += units
            inventory.available_units += units
            inventory.save()
        except BloodInventory.DoesNotExist:
            BloodInventory.objects.create(blood_type=blood_type, total_units=units, available_units=units)
        
        headers = self.get_success_headers(serializer.data)
        return Response(serializer.data, status=status.HTTP_201_CREATED, headers=headers)

    @action(detail=False, methods=['get'])
    def by_blood_type(self, request):
        blood_type = request.query_params.get('blood_type')
        if blood_type:
            donations = Donation.objects.filter(blood_type=blood_type)
            serializer = self.get_serializer(donations, many=True)
            return Response(serializer.data)
        return Response({'error': 'blood_type parameter required'}, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=False, methods=['get'])
    def statistics(self, request):
        total_donations = Donation.objects.count()
        total_units = sum(d.amount_units for d in Donation.objects.all())
        return Response({
            'total_donations': total_donations,
            'total_units_collected': total_units
        })
