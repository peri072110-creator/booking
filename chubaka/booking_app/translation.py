from modeltranslation.admin import TranslationAdmin
from modeltranslation.translator import  TranslationOptions, register
from .models import Country, City, Service, Hotel, Room, Booking

@register(Country)
class CountryTranslationOptions(TranslationOptions):
    fields = ('country_name',)
@register(City)
class CityTranslationOptions(TranslationOptions):
    fields = ('city_name',)
@register(Service)
class ServiceTranslationOptions(TranslationOptions):
    fields = ('service_name',)
@register(Hotel)
class HotelTranslationOptions(TranslationOptions):
    fields = ('hotel_name','description')
@register(Room)
class RoomTranslationOptions(TranslationOptions):
    fields = ('description',)

@register(Booking)
class BookingAdmin(TranslationAdmin):
    fields = ()