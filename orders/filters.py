from django_filters import rest_framework as filters

from .choices import LensTypeChoices
from .models import LensOrder


class LensOrderFilter(filters.FilterSet):
    laboratory = filters.CharFilter(lookup_expr='iexact')
    is_surgery = filters.BooleanFilter(method='filter_is_surgery')

    def filter_is_surgery(self, queryset, name, value):
        if value:
            return queryset.filter(lens_type=LensTypeChoices.LIO)
        return queryset.exclude(lens_type=LensTypeChoices.LIO)

    class Meta:
        model = LensOrder
        fields = ['status', 'laboratory', 'is_surgery']
