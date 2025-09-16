from django.contrib import admin
from .models import Cliente, Producto

# Registrar Cliente simple
admin.site.register(Cliente)

class StockBajoFilter(admin.SimpleListFilter):
    title = 'Stock Bajo'
    parameter_name = 'stock_bajo'

    def lookups(self, request, model_admin):
        return (
            ('SI', 'Menor a 10'),
            ('NO', 'Mayor o igual a 10'),
        )

    def queryset(self, request, queryset):
        if self.value() == 'SI':
            return queryset.filter(stock__lt=10)
        if self.value() == 'NO':
            return queryset.filter(stock__gte=10)

        
@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'marca', 'precio', 'stock', 'estado', 'fecha_ingreso', 'fecha_salida')
    list_display_links = ('nombre', 'marca')
    list_filter = ('marca', 'estado', 'fecha_ingreso',StockBajoFilter)
    search_fields = ('nombre', 'marca')
    ordering = ('-fecha_ingreso',)
    list_editable = ('precio', 'stock', 'estado')

    
    actions = ['incrementar_stock_20']

    def incrementar_stock_20(self, request, queryset):
        for producto in queryset:
            producto.stock += 20
            producto.save()
        self.message_user(request, "Se incrementó el stock en +20 unidades para los productos seleccionados")

    incrementar_stock_20.short_description = "Incrementar stock en +20"

