from django.core.management.base import BaseCommand
from apps.users.models import User
from apps.boards.models import Board, BoardMember, List
from apps.tasks.models import Task


class Command(BaseCommand):
    help = 'Seed the database with test data'

    def handle(self, *args, **options):
        self.stdout.write('Seeding database...')

        # Create users
        abdullah = User.objects.filter(email='abdullah@test.com').first()
        if not abdullah:
            abdullah = User(email='abdullah@test.com', name='Abdullah TESTER')
            abdullah.set_password('password123')
            abdullah.save()
            self.stdout.write(f'Created user: {abdullah.email}')
        else:
            self.stdout.write(f'User already exists: {abdullah.email}')

        khalid = User.objects.filter(email='khalid@test.com').first()
        if not khalid:
            khalid = User(email='khalid@test.com', name='Khalid TESTER')
            khalid.set_password('password123')
            khalid.save()
            self.stdout.write(f'Created user: {khalid.email}')
        else:
            self.stdout.write(f'User already exists: {khalid.email}')

        # Create board
        board = Board.objects.filter(title='Project Alpha').first()
        if not board:
            board = Board.objects.create(
                title='Project Alpha',
                owner=abdullah
            )
            self.stdout.write(f'Created board: {board.title}')

            # Add members
            BoardMember.objects.create(board=board, user=abdullah, role='admin')
            BoardMember.objects.create(board=board, user=khalid, role='member')
            self.stdout.write('Added board members')

            # Create lists
            todo_list = List.objects.create(title='To Do', board=board, position=0)
            in_progress_list = List.objects.create(title='In Progress', board=board, position=1)
            done_list = List.objects.create(title='Done', board=board, position=2)
            self.stdout.write('Created lists')

            # Create tasks
            Task.objects.create(
                title='Research competitors',
                list=todo_list,
                position=0,
                assignee=abdullah
            )
            Task.objects.create(
                title='Write proposal',
                list=todo_list,
                position=1
            )
            Task.objects.create(
                title='Design mockups',
                list=in_progress_list,
                position=0,
                assignee=khalid
            )
            Task.objects.create(
                title='Setup repository',
                list=done_list,
                position=0,
                assignee=abdullah
            )
            self.stdout.write('Created tasks')
        else:
            self.stdout.write(f'Board already exists: {board.title}')

        self.stdout.write(self.style.SUCCESS('Database seeded successfully!'))
