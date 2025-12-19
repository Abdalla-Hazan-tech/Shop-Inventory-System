from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = [
    ]

    operations = [
        migrations.CreateModel(
            name='StockIn',
            fields=[
                ('id', models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('quantity', models.IntegerField()),
                ('price', models.DecimalField(decimal_places=2, max_digits=10, help_text='Buying price per unit')),
                ('date', models.DateTimeField(auto_now_add=True)),
                ('note', models.TextField(blank=True, null=True)),
                ('product', models.ForeignKey(on_delete=models.deletion.CASCADE, to='products.Product')),
                ('supplier', models.ForeignKey(blank=True, null=True, on_delete=models.deletion.SET_NULL, to='suppliers.Supplier')),
            ],
        ),
    ]
