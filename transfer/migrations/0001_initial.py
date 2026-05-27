from django.db import migrations, models
import transfer.models


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name='TransferRecord',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('record_id', models.CharField(default=transfer.models.gen_id, max_length=64, unique=True)),
                ('customer', models.CharField(db_index=True, max_length=200)),
                ('date', models.DateField()),
                ('currency', models.CharField(choices=[('USD', 'USD'), ('RMB', 'RMB')], default='USD', max_length=10)),
                ('type', models.CharField(choices=[
                    ('received', 'Money Received From Customer'),
                    ('paid_balance', 'Payment Made For Customer From Balance'),
                    ('paid_credit', 'Payment Made For Customer On Credit'),
                    ('refund', 'Refund / Returned To Customer'),
                    ('plus', 'Correction Plus'),
                    ('minus', 'Correction Minus'),
                ], default='received', max_length=20)),
                ('amount', models.DecimalField(decimal_places=2, default=0, max_digits=15)),
                ('rate', models.CharField(blank=True, max_length=20)),
                ('paid_to', models.CharField(blank=True, max_length=200)),
                ('reference', models.CharField(blank=True, max_length=200)),
                ('notes', models.TextField(blank=True)),
                ('settlements_json', models.TextField(blank=True, default='[]')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
            ],
            options={'verbose_name': 'Transfer Record', 'ordering': ['date', 'created_at']},
        ),
    ]
