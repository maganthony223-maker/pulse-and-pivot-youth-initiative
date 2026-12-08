from django.db import models
from django.urls import reverse
from django.utils.text import slugify


class SiteSettings(models.Model):
    site_name = models.CharField(max_length=120, default="Pulse and Pivot Youth Initiative")
    tagline = models.CharField(max_length=200, default="Check Your Vitals, Change Your Future.")
    logo = models.ImageField("Logo", upload_to="site/", blank=True, help_text="Leave empty to use the default logo.")
    hero_image = models.ImageField("Hero background photo", upload_to="site/", blank=True)
    hero_title = models.CharField(max_length=160, default="Know your vitals. Make your pivot.")
    hero_subtitle = models.TextField(default="We help young people check in on their health, strengths and goals, then turn boldly toward the life they want.")
    short_description = models.TextField(default="Pulse and Pivot Youth Initiative helps young people check their vitals and change their future. We inspire and equip them with skills, knowledge and support to look after their health and build the life they want.")
    full_summary = models.TextField(default="Pulse and Pivot Youth Initiative is a youth initiative that helps young people see where they stand, then turn toward where they want to go. \"Pulse\" is checking in on your health, strengths and goals. \"Pivot\" is making a bold change once you know. Through awareness, skills training, mentorship and community action, we give young people the confidence and support to lead positive change in their communities.")
    vision = models.TextField(default="A generation of healthy, confident young people who know their vitals, make bold pivots, and lead change in their communities.")
    mission = models.TextField(default="To inspire and equip young people with skills, knowledge and support to look after their health and change their future.")
    about_image = models.ImageField("About section photo", upload_to="site/", blank=True)

    email = models.EmailField(default="pulsepivotyouthinitiative@gmail.com")
    phone_1 = models.CharField(max_length=40, default="+256 705 147803")
    phone_2 = models.CharField(max_length=40, blank=True, default="+256 707 488023")
    address = models.CharField(max_length=200, blank=True)

    tiktok = models.URLField(blank=True)
    facebook = models.URLField(blank=True)
    instagram = models.URLField(blank=True)
    whatsapp = models.URLField(blank=True, help_text="e.g. https://wa.me/256705147803 or a WhatsApp group/channel link")
    youtube = models.URLField(blank=True)
    twitter_x = models.URLField("X (Twitter)", blank=True)

    footer_note = models.CharField(max_length=200, blank=True, default="Check your vitals. Pivot with purpose. Lead and give back.")

    class Meta:
        verbose_name = "Site settings"
        verbose_name_plural = "Site settings"

    def __str__(self):
        return "Site settings"

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    def delete(self, *args, **kwargs):
        pass

    @classmethod
    def load(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj

    @property
    def socials(self):
        items = [("TikTok", self.tiktok), ("Facebook", self.facebook), ("Instagram", self.instagram),
                 ("WhatsApp", self.whatsapp), ("YouTube", self.youtube), ("X", self.twitter_x)]
        return [(n, u) for n, u in items if u]

    @property
    def phone_link(self):
        return "".join(c for c in self.phone_1 if c.isdigit() or c == "+")


class Program(models.Model):
    title = models.CharField(max_length=120)
    slug = models.SlugField(unique=True, blank=True)
    icon = models.CharField(max_length=8, blank=True, default="💙", help_text="An emoji shown when there is no image.")
    summary = models.CharField(max_length=220, help_text="Short line shown on the program card.")
    description = models.TextField(blank=True, help_text="Full details shown on the program page.")
    image = models.ImageField(upload_to="programs/", blank=True)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField("Show on website", default=True)

    class Meta:
        ordering = ["order", "title"]

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            base = slugify(self.title) or "program"
            slug, i = base, 2
            while Program.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug, i = f"{base}-{i}", i + 1
            self.slug = slug
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse("program_detail", args=[self.slug])


class GalleryImage(models.Model):
    image = models.ImageField(upload_to="gallery/")
    caption = models.CharField(max_length=160, blank=True)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField("Show on website", default=True)

    class Meta:
        ordering = ["order", "-id"]

    def __str__(self):
        return self.caption or f"Photo {self.pk}"


class TeamMember(models.Model):
    name = models.CharField(max_length=120)
    role = models.CharField(max_length=120)
    photo = models.ImageField(upload_to="team/", blank=True)
    bio = models.CharField(max_length=240, blank=True)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField("Show on website", default=True)

    class Meta:
        ordering = ["order", "name"]

    def __str__(self):
        return f"{self.name} ({self.role})"


class ContactMessage(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField()
    message = models.TextField()
    created = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ["-created"]

    def __str__(self):
        return f"{self.name} - {self.created:%d %b %Y}"
