import unittest

from flaskr import create_app
from models import db, Question, Category


class TriviaTestCase(unittest.TestCase):
    """This class represents the trivia test case"""

    def setUp(self):
        """Define test variables and initialize app."""
        self.database_name = "trivia_test"
        self.database_user = "krozsad"
        self.database_password = ""
        self.database_host = "localhost:5432"
        self.database_path = f"postgresql://{self.database_user}:{self.database_password}@{self.database_host}/{self.database_name}"

        # Create app with the test configuration
        self.app = create_app({
            "SQLALCHEMY_DATABASE_URI": self.database_path,
            "SQLALCHEMY_TRACK_MODIFICATIONS": False,
            "TESTING": True
        })
        self.client = self.app.test_client()

        # Bind the app to the current context and create all tables
        with self.app.app_context():
            db.create_all()
            db.session.query(Question).delete()
            db.session.query(Category).delete()
            db.session.commit()

            science = Category(type='Science')
            science.id = 1
            art = Category(type='Art')
            art.id = 2
            db.session.add_all([science, art])
            db.session.commit()

            seeded_questions = [
                Question(
                    question='What is the title of this seeded question?',
                    answer='Seed answer',
                    category=science.id,
                    difficulty=1
                ),
                Question(
                    question='Another science question',
                    answer='Another answer',
                    category=science.id,
                    difficulty=2
                ),
                Question(
                    question='Who painted the Mona Lisa?',
                    answer='Leonardo da Vinci',
                    category=art.id,
                    difficulty=2
                ),
            ]
            db.session.add_all(seeded_questions)
            db.session.commit()

    def tearDown(self):
        """Executed after each test"""
        with self.app.app_context():
            db.session.query(Question).delete()
            db.session.query(Category).delete()
            db.session.commit()
            db.session.remove()

    def test_get_categories(self):
        res = self.client.get('/categories')
        data = res.get_json()

        self.assertEqual(res.status_code, 200)
        self.assertTrue(data['success'])
        self.assertTrue(data['categories'])

    def test_get_questions_by_category_not_found(self):
        res = self.client.get('/categories/9999/questions')
        data = res.get_json()

        self.assertEqual(res.status_code, 404)
        self.assertFalse(data['success'])
        self.assertEqual(data['error'], 404)
        self.assertEqual(data['message'], 'resource not found')

    def test_get_questions(self):
        res = self.client.get('/questions')
        data = res.get_json()

        self.assertEqual(res.status_code, 200)
        self.assertTrue(data['success'])
        self.assertIn('questions', data)
        self.assertIn('total_questions', data)
        self.assertIn('categories', data)
        self.assertIsInstance(data['questions'], list)


    def test_get_questions_not_found(self):
        res = self.client.get('/questions?page=9999')
        data = res.get_json()

        self.assertEqual(res.status_code, 404)
        self.assertFalse(data['success'])
        self.assertEqual(data['error'], 404)
        self.assertEqual(data['message'], 'resource not found')


    def test_create_question(self):
        new_question = {
            'question': 'What color is the sky?',
            'answer': 'Blue',
            'category': '1',
            'difficulty': 1
        }

        res = self.client.post('/questions', json=new_question)
        data = res.get_json()

        self.assertEqual(res.status_code, 200)
        self.assertTrue(data['success'])
        self.assertIn('created', data)


    def test_create_question_bad_request(self):
        new_question = {
            'question': 'What color is the sky?',
            'category': '1',
            'difficulty': 1
        }

        res = self.client.post('/questions', json=new_question)
        data = res.get_json()

        self.assertEqual(res.status_code, 400)
        self.assertFalse(data['success'])
        self.assertEqual(data['error'], 400)
        self.assertEqual(data['message'], 'bad request')


    def test_search_questions(self):
        res = self.client.post('/questions', json={'searchTerm': 'title'})
        data = res.get_json()

        self.assertEqual(res.status_code, 200)
        self.assertTrue(data['success'])
        self.assertIn('questions', data)
        self.assertIn('total_questions', data)
        self.assertIsInstance(data['questions'], list)


    def test_delete_question(self):
        with self.app.app_context():
            question = Question(
                question='Temporary question',
                answer='Temporary answer',
                category=1,
                difficulty=1
            )
            question.insert()
            question_id = question.id

        res = self.client.delete(f'/questions/{question_id}')
        data = res.get_json()

        self.assertEqual(res.status_code, 200)
        self.assertTrue(data['success'])
        self.assertEqual(data['deleted'], question_id)

    
    def test_delete_question_not_found(self):
        res = self.client.delete('/questions/999999')
        data = res.get_json()

        self.assertEqual(res.status_code, 404)
        self.assertFalse(data['success'])
        self.assertEqual(data['error'], 404)
        self.assertEqual(data['message'], 'resource not found')

    def test_play_quiz(self):
        res = self.client.post('/quizzes', json={
            'previous_questions': [],
            'quiz_category': {'type': 'click', 'id': 0}
        })
        data = res.get_json()

        self.assertEqual(res.status_code, 200)
        self.assertTrue(data['success'])
        self.assertIn('question', data)

    def test_play_quiz_bad_request(self):
        res = self.client.post('/quizzes')
        data = res.get_json()

        self.assertEqual(res.status_code, 400)
        self.assertFalse(data['success'])
        self.assertEqual(data['error'], 400)
        self.assertEqual(data['message'], 'bad request')
    
    def test_get_questions_by_category(self):
        with self.app.app_context():
            question = Question(
                question='Category test question',
                answer='Category test answer',
                category=1,
                difficulty=1
            )
            question.insert()

        res = self.client.get('/categories/1/questions')
        data = res.get_json()

        self.assertEqual(res.status_code, 200)
        self.assertTrue(data['success'])
        self.assertIn('questions', data)
        self.assertIn('total_questions', data)
        self.assertEqual(data['current_category'], 'Science')

    def test_search_questions_bad_request(self):
        res = self.client.post('/questions', json={})
        data = res.get_json()

        self.assertEqual(res.status_code, 400)
        self.assertFalse(data['success'])
        self.assertEqual(data['error'], 400)
        self.assertEqual(data['message'], 'bad request')

    
    def test_search_questions_no_results(self):
        res = self.client.post('/questions', json={'searchTerm': 'zzzzzzzz'})
        data = res.get_json()

        self.assertEqual(res.status_code, 200)
        self.assertTrue(data['success'])
        self.assertEqual(data['questions'], [])
        self.assertEqual(data['total_questions'], 0)


# Make the tests conveniently executable
if __name__ == "__main__":
    unittest.main()
