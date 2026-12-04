from django.db import models

class ContactMessage(models.Model):
    name = models.CharField(max_length=150, verbose_name="Your Name")
    email = models.EmailField(verbose_name="Your Email")
    subject = models.CharField(max_length=200, verbose_name="Subject", default="Portfolio Inquiry")
    message = models.TextField(verbose_name="Message")
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ['-created_at']
        verbose_name = "Contact Message"
        verbose_name_plural = "Contact Messages"

    def __str__(self):
        return f"{self.name} - {self.subject} ({self.created_at.strftime('%Y-%m-%d %H:%M')})"
