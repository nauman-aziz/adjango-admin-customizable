from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from blogs.models import Post
from django.utils import timezone

class Command(BaseCommand):
    help = 'Create sample blog posts'

    def handle(self, *args, **options):
        # Create users if they don't exist
        user1, _ = User.objects.get_or_create(username='john', defaults={'email': 'john@example.com'})
        user2, _ = User.objects.get_or_create(username='jane', defaults={'email': 'jane@example.com'})
        
        # Create sample posts
        posts_data = [
            {'title': 'Django Tutorial', 'content': 'Learn Django web framework basics'},
            {'title': 'Python Tips', 'content': 'Advanced Python programming techniques'},
            {'title': 'Web Development', 'content': 'Modern web development practices'},
        ]
        
        for i, post_data in enumerate(posts_data):
            post, created = Post.objects.get_or_create(
                title=post_data['title'],
                defaults={'content': post_data['content']}
            )
            if created:
                post.authors.add(user1 if i % 2 == 0 else user2)
                self.stdout.write(f'Created post: {post.title}')
            else:
                self.stdout.write(f'Post already exists: {post.title}')