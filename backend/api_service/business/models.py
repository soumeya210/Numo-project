# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


class Activities(models.Model):
    activity_id = models.AutoField(primary_key=True)
    creche = models.ForeignKey('Creches', models.DO_NOTHING)
    child = models.ForeignKey('Children', models.DO_NOTHING)
    educator_id = models.IntegerField(db_column='educator_id', blank=True, null=True)
    activity_date = models.DateField()
    title = models.CharField(max_length=150)
    description = models.TextField(blank=True, null=True)
    activity_type = models.CharField(max_length=100, blank=True, null=True)
    notes = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'Activities'


class Announcements(models.Model):
    announcement_id = models.AutoField(primary_key=True)
    creche = models.ForeignKey('Creches', models.DO_NOTHING)
    admin_id = models.IntegerField(db_column='admin_id', blank=True, null=True)
    title = models.CharField(max_length=200)
    content = models.TextField()
    published_at = models.DateTimeField()
    is_published = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'Announcements'


class Attendance(models.Model):
    attendance_id = models.AutoField(primary_key=True)
    child = models.ForeignKey('Children', models.DO_NOTHING)
    attendance_date = models.DateField()
    status = models.CharField(max_length=7)
    arrival_time = models.TimeField(blank=True, null=True)
    departure_time = models.TimeField(blank=True, null=True)
    recorded_by = models.IntegerField(db_column='recorded_by', blank=True, null=True)
    notes = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'Attendance'
        unique_together = (('child', 'attendance_date'),)


class Authorizedpersons(models.Model):
    authorized_person_id = models.AutoField(primary_key=True)
    child = models.ForeignKey('Children', models.DO_NOTHING)
    full_name = models.CharField(max_length=100)
    relationship = models.CharField(max_length=50, blank=True, null=True)
    phone = models.CharField(max_length=20, blank=True, null=True)
    is_authorized = models.IntegerField(blank=True, null=True)
    created_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'AuthorizedPersons'


class Childguardians(models.Model):
    pk = models.CompositePrimaryKey('child_id', 'parent_id')
    child = models.ForeignKey('Children', models.DO_NOTHING)
    parent_id = models.IntegerField(db_column='parent_id')
    relationship = models.CharField(max_length=50, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'ChildGuardians'


class Children(models.Model):
    child_id = models.AutoField(primary_key=True)
    creche = models.ForeignKey('Creches', models.DO_NOTHING)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    birth_date = models.DateField()
    gender = models.CharField(max_length=6, blank=True, null=True)
    medical_notes = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField()
    group = models.ForeignKey('Groups', models.DO_NOTHING, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'Children'


class Creches(models.Model):
    creche_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=150)
    address = models.CharField(max_length=255, blank=True, null=True)
    phone = models.CharField(max_length=30, blank=True, null=True)
    email = models.CharField(max_length=150, blank=True, null=True)
    created_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'Creches'


class Dailyreports(models.Model):
    report_id = models.AutoField(primary_key=True)
    child = models.ForeignKey(Children, models.DO_NOTHING)
    educator_id = models.IntegerField(db_column='educator_id', blank=True, null=True)
    report_date = models.DateField()
    observation = models.TextField(blank=True, null=True)
    mood = models.CharField(max_length=50, blank=True, null=True)
    created_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'DailyReports'


class Groups(models.Model):
    group_id = models.AutoField(primary_key=True)
    creche = models.ForeignKey(Creches, models.DO_NOTHING)
    name = models.CharField(max_length=100)
    age_range = models.CharField(max_length=100, blank=True, null=True)
    educator_id = models.IntegerField(db_column='educator_id', blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'Groups'
        unique_together = (('creche', 'name'),)


class Meals(models.Model):
    meal_id = models.AutoField(primary_key=True)
    child = models.ForeignKey(Children, models.DO_NOTHING)
    recorded_by = models.IntegerField(db_column='recorded_by', blank=True, null=True)
    meal_date = models.DateField()
    meal_type = models.CharField(max_length=9)
    meal_time = models.TimeField(blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    amount_eaten = models.CharField(max_length=4, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'Meals'


class Media(models.Model):
    media_id = models.AutoField(primary_key=True)
    child = models.ForeignKey(Children, models.DO_NOTHING)
    uploaded_by = models.ForeignKey('Users', models.DO_NOTHING, db_column='uploaded_by', blank=True, null=True)
    file_url = models.CharField(max_length=500)
    media_type = models.CharField(max_length=5)
    caption = models.CharField(max_length=255, blank=True, null=True)
    uploaded_by = models.IntegerField(db_column='uploaded_by', blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'Media'


class Menus(models.Model):
    menu_id = models.AutoField(primary_key=True)
    creche = models.ForeignKey(Creches, models.DO_NOTHING)
    menu_date = models.DateField()
    meal_type = models.CharField(max_length=9)
    description = models.TextField()
    created_by = models.IntegerField(db_column='created_by', blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'Menus'
        unique_together = (('creche', 'menu_date', 'meal_type'),)


class Naps(models.Model):
    nap_id = models.AutoField(primary_key=True)
    child = models.ForeignKey(Children, models.DO_NOTHING)
    recorded_by = models.IntegerField(db_column='recorded_by', blank=True, null=True)
    nap_date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField(blank=True, null=True)
    notes = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'Naps'


class Payments(models.Model):
    payment_id = models.AutoField(primary_key=True)
    child = models.ForeignKey(Children, models.DO_NOTHING)
    amount_due = models.DecimalField(max_digits=10, decimal_places=2)
    amount_paid = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    due_date = models.DateField(blank=True, null=True)
    payment_status = models.CharField(max_length=14, blank=True, null=True)
    payment_method = models.CharField(max_length=50, blank=True, null=True)
    paid_at = models.DateTimeField(blank=True, null=True)
    created_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'Payments'


class Paymenttransactions(models.Model):
    transaction_id = models.AutoField(primary_key=True)
    payment = models.ForeignKey(Payments, models.DO_NOTHING)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_method = models.CharField(max_length=50)
    provider = models.CharField(max_length=100, blank=True, null=True)
    transaction_reference = models.CharField(unique=True, max_length=255, blank=True, null=True)
    status = models.CharField(max_length=10)
    transaction_date = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'PaymentTransactions'
