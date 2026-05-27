from django.db import migrations, models
import bureau.models


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name='BureauSettings',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('usd', models.DecimalField(decimal_places=2, default=0, max_digits=15)),
                ('rmb', models.DecimalField(decimal_places=2, default=0, max_digits=15)),
                ('digital', models.DecimalField(decimal_places=2, default=0, max_digits=15)),
                ('seq', models.IntegerField(default=9915)),
                ('updated_at', models.DateTimeField(auto_now=True)),
            ],
            options={'verbose_name': 'Bureau Settings', 'verbose_name_plural': 'Bureau Settings'},
        ),
        migrations.CreateModel(
            name='TransferCode',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('record_id', models.CharField(default=bureau.models.gen_id, max_length=64, unique=True)),
                ('date', models.DateField()),
                ('code', models.CharField(max_length=32, unique=True)),
                ('sender', models.CharField(max_length=200)),
                ('sender_phone', models.CharField(blank=True, max_length=50)),
                ('receiver', models.CharField(max_length=200)),
                ('receiver_phone', models.CharField(blank=True, max_length=50)),
                ('amount', models.DecimalField(decimal_places=2, default=0, max_digits=15)),
                ('currency', models.CharField(default='RMB ¥', max_length=20)),
                ('rate', models.DecimalField(decimal_places=4, default=0, max_digits=12)),
                ('usd_value', models.DecimalField(decimal_places=2, default=0, max_digits=15)),
                ('channel', models.CharField(blank=True, max_length=50)),
                ('payout', models.CharField(blank=True, max_length=50)),
                ('charge', models.DecimalField(decimal_places=2, default=0, max_digits=10)),
                ('staff', models.CharField(blank=True, max_length=100)),
                ('note', models.TextField(blank=True)),
                ('message', models.TextField(blank=True)),
                ('status', models.CharField(choices=[('ISSUED', 'Issued'), ('PAID', 'Paid'), ('CANCELLED', 'Cancelled')], default='ISSUED', max_length=20)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
            ],
            options={'verbose_name': 'Transfer Code', 'ordering': ['-created_at']},
        ),
        migrations.CreateModel(
            name='DepotPayment',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('record_id', models.CharField(default=bureau.models.gen_id, max_length=64, unique=True)),
                ('date_code', models.CharField(blank=True, max_length=20)),
                ('date_paid', models.DateField()),
                ('amount', models.DecimalField(decimal_places=2, default=0, max_digits=15)),
                ('code', models.CharField(blank=True, max_length=32)),
                ('rate', models.DecimalField(decimal_places=4, default=0, max_digits=12)),
                ('type', models.CharField(default='USD CASH', max_length=50)),
                ('usd_out', models.DecimalField(decimal_places=2, default=0, max_digits=15)),
                ('rmb_out', models.DecimalField(decimal_places=2, default=0, max_digits=15)),
                ('digital_out', models.DecimalField(decimal_places=2, default=0, max_digits=15)),
                ('party', models.CharField(blank=True, max_length=200)),
                ('note', models.TextField(blank=True)),
                ('status', models.CharField(default='PAID', max_length=20)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
            ],
            options={'verbose_name': 'Depot Payment', 'ordering': ['-created_at']},
        ),
        migrations.CreateModel(
            name='LedgerEntry',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('record_id', models.CharField(default=bureau.models.gen_id, max_length=64, unique=True)),
                ('date', models.DateField()),
                ('type', models.CharField(blank=True, max_length=60)),
                ('ref', models.CharField(blank=True, max_length=60)),
                ('party', models.CharField(blank=True, max_length=200)),
                ('receiver', models.CharField(blank=True, max_length=200)),
                ('mode', models.CharField(blank=True, max_length=50)),
                ('rate', models.DecimalField(decimal_places=4, default=0, max_digits=12)),
                ('usd_in', models.DecimalField(decimal_places=2, default=0, max_digits=15)),
                ('rmb_in', models.DecimalField(decimal_places=2, default=0, max_digits=15)),
                ('digital_in', models.DecimalField(decimal_places=2, default=0, max_digits=15)),
                ('usd_out', models.DecimalField(decimal_places=2, default=0, max_digits=15)),
                ('rmb_out', models.DecimalField(decimal_places=2, default=0, max_digits=15)),
                ('digital_out', models.DecimalField(decimal_places=2, default=0, max_digits=15)),
                ('note', models.TextField(blank=True)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
            ],
            options={'verbose_name': 'Ledger Entry', 'verbose_name_plural': 'Ledger Entries', 'ordering': ['-date', '-created_at']},
        ),
        migrations.CreateModel(
            name='DailyClosing',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('record_id', models.CharField(default=bureau.models.gen_id, max_length=64, unique=True)),
                ('date', models.DateField()),
                ('physical_usd', models.DecimalField(decimal_places=2, default=0, max_digits=15)),
                ('physical_rmb', models.DecimalField(decimal_places=2, default=0, max_digits=15)),
                ('physical_digital', models.DecimalField(decimal_places=2, default=0, max_digits=15)),
                ('expected_usd', models.DecimalField(decimal_places=2, default=0, max_digits=15)),
                ('expected_rmb', models.DecimalField(decimal_places=2, default=0, max_digits=15)),
                ('expected_digital', models.DecimalField(decimal_places=2, default=0, max_digits=15)),
                ('diff_usd', models.DecimalField(decimal_places=2, default=0, max_digits=15)),
                ('diff_rmb', models.DecimalField(decimal_places=2, default=0, max_digits=15)),
                ('diff_digital', models.DecimalField(decimal_places=2, default=0, max_digits=15)),
                ('note', models.TextField(blank=True)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
            ],
            options={'verbose_name': 'Daily Closing', 'ordering': ['-date', '-created_at']},
        ),
    ]
