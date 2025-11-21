from django.db import models
from django.contrib.auth import get_user_model
from django.core.mail import send_mail
from django.conf import settings

User = get_user_model()


class VisitRequest(models.Model):
    """Property visit booking model"""
    
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('accepted', 'Accepted'),
        ('declined', 'Declined'),
    ]
    
    buyer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='visit_requests', limit_choices_to={'role': 'buyer'})
    agent = models.ForeignKey(User, on_delete=models.CASCADE, related_name='received_visit_requests', limit_choices_to={'role': 'agent'})
    property = models.ForeignKey('properties.Property', on_delete=models.CASCADE, related_name='visit_requests')
    preferred_date = models.DateField()
    preferred_time = models.TimeField()
    message = models.TextField(blank=True, null=True, help_text="Additional message from buyer")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Visit Request'
        verbose_name_plural = 'Visit Requests'
        ordering = ['-created_at']
        unique_together = ['buyer', 'property', 'preferred_date', 'preferred_time']
    
    def __str__(self):
        return f"Visit request from {self.buyer.username} for {self.property.title}"
    
    def accept(self):
        """Accept the visit request and send email notification"""
        self.status = 'accepted'
        self.save()
        self.send_notification('accepted')
    
    def decline(self):
        """Decline the visit request and send email notification"""
        self.status = 'declined'
        self.save()
        self.send_notification('declined')
    
    def send_notification(self, action):
        """Send email notification to buyer and agent"""
        if action == 'accepted':
            subject = f"Visit Request Accepted - {self.property.title}"
            buyer_message = f"""
            Hello {self.buyer.get_full_name() or self.buyer.username},
            
            Your visit request for {self.property.title} has been accepted by {self.agent.get_full_name() or self.agent.username}.
            
            Visit Details:
            - Property: {self.property.title}
            - Address: {self.property.address}
            - Date: {self.preferred_date}
            - Time: {self.preferred_time}
            - Agent: {self.agent.get_full_name() or self.agent.username}
            - Agent Email: {self.agent.email}
            
            Please contact the agent if you need to reschedule.
            
            Best regards,
            Real Estate Team
            """
            
            agent_message = f"""
            Hello {self.agent.get_full_name() or self.agent.username},
            
            You have accepted a visit request for {self.property.title}.
            
            Visit Details:
            - Buyer: {self.buyer.get_full_name() or self.buyer.username}
            - Buyer Email: {self.buyer.email}
            - Date: {self.preferred_date}
            - Time: {self.preferred_time}
            - Property: {self.property.title}
            - Address: {self.property.address}
            
            Best regards,
            Real Estate Team
            """
        elif action == 'declined':
            subject = f"Visit Request Declined - {self.property.title}"
            buyer_message = f"""
            Hello {self.buyer.get_full_name() or self.buyer.username},
            
            Unfortunately, your visit request for {self.property.title} has been declined by {self.agent.get_full_name() or self.agent.username}.
            
            Visit Details:
            - Property: {self.property.title}
            - Date: {self.preferred_date}
            - Time: {self.preferred_time}
            
            Please feel free to request another time slot or contact the agent directly.
            
            Best regards,
            Real Estate Team
            """
            
            agent_message = f"""
            Hello {self.agent.get_full_name() or self.agent.username},
            
            You have declined a visit request for {self.property.title}.
            
            Visit Details:
            - Buyer: {self.buyer.get_full_name() or self.buyer.username}
            - Buyer Email: {self.buyer.email}
            - Date: {self.preferred_date}
            - Time: {self.preferred_time}
            - Property: {self.property.title}
            
            Best regards,
            Real Estate Team
            """
        else:  # new request
            subject = f"New Visit Request - {self.property.title}"
            buyer_message = f"""
            Hello {self.buyer.get_full_name() or self.buyer.username},
            
            Your visit request for {self.property.title} has been submitted successfully.
            
            Visit Details:
            - Property: {self.property.title}
            - Address: {self.property.address}
            - Date: {self.preferred_date}
            - Time: {self.preferred_time}
            - Agent: {self.agent.get_full_name() or self.agent.username}
            
            You will be notified once the agent responds to your request.
            
            Best regards,
            Real Estate Team
            """
            
            agent_message = f"""
            Hello {self.agent.get_full_name() or self.agent.username},
            
            You have received a new visit request for {self.property.title}.
            
            Visit Details:
            - Buyer: {self.buyer.get_full_name() or self.buyer.username}
            - Buyer Email: {self.buyer.email}
            - Date: {self.preferred_date}
            - Time: {self.preferred_time}
            - Property: {self.property.title}
            - Address: {self.property.address}
            - Message: {self.message or 'No additional message'}
            
            Please log in to your dashboard to accept or decline this request.
            
            Best regards,
            Real Estate Team
            """
        
        # Send email to buyer
        if self.buyer.email:
            try:
                send_mail(
                    subject,
                    buyer_message,
                    settings.DEFAULT_FROM_EMAIL,
                    [self.buyer.email],
                    fail_silently=False,
                )
            except Exception as e:
                print(f"Error sending email to buyer: {e}")
        
        # Send email to agent
        if self.agent.email:
            try:
                send_mail(
                    subject,
                    agent_message,
                    settings.DEFAULT_FROM_EMAIL,
                    [self.agent.email],
                    fail_silently=False,
                )
            except Exception as e:
                print(f"Error sending email to agent: {e}")
    
    def save(self, *args, **kwargs):
        is_new = self.pk is None
        super().save(*args, **kwargs)
        if is_new:
            self.send_notification('new')
