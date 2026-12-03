from django.contrib import admin
from .models.user import User
from .models.landlord_profile import LandlordProfile
from .models.tenant_profile import TenantProfile
# Register your models here.

admin.site.register(User)
admin.site.register(LandlordProfile)
admin.site.register(TenantProfile)
