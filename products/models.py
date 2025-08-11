from django.db import models
from django.utils.text import slugify



class Product(models.Model):
    name = models.CharField(max_length=200, verbose_name="nombre")
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    description = models.TextField(max_length=300, verbose_name="descripcion")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="precio")
    available = models.BooleanField(default=True, verbose_name="disponible")
    photo = models.ImageField(
        upload_to="products/%Y/%m/%d",
        null=True,
        blank=True,
        verbose_name="foto"
    )
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created']
        verbose_name = 'Producto'
        verbose_name_plural = 'Productos'

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name
