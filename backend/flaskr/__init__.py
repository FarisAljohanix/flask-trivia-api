from flask import Flask, request, abort, jsonify
from flask_cors import CORS
import random

from models import setup_db, Question, Category, db

QUESTIONS_PER_PAGE = 10

def create_app(test_config=None):
    app = Flask(__name__)

    if test_config is None:
        setup_db(app)
    else:
        database_path = test_config.get('SQLALCHEMY_DATABASE_URI')
        setup_db(app, database_path=database_path)

    def paginate_questions(request, selection):
        page = request.args.get('page', 1, type=int)
        start = (page - 1) * QUESTIONS_PER_PAGE
        end = start + QUESTIONS_PER_PAGE
        formatted_questions = [question.format() for question in selection]
        return formatted_questions[start:end]

    CORS(app, resources={r"/*": {"origins": "*"}})

    with app.app_context():
        db.create_all()

    @app.after_request
    def after_request(response):
        response.headers.add('Access-Control-Allow-Headers', 'Content-Type, Authorization')
        response.headers.add('Access-Control-Allow-Methods', 'GET, POST, PATCH, DELETE, OPTIONS')
        return response

    @app.route("/categories")
    def get_categories():
        categories = Category.query.order_by(Category.id).all()
        formatted_categories = {category.id: category.type for category in categories}

        return jsonify({
            'success': True,
            'categories': formatted_categories
        })


    @app.route('/questions')
    def get_questions():
        all_questions = Question.query.order_by(Question.id).all()
        current_questions = paginate_questions(request, all_questions)
        if len(current_questions) == 0:
            abort(404)

        categories = Category.query.order_by(Category.id).all()
        formatted_categories = {category.id: category.type for category in categories}

        return jsonify({
            'success': True,
            'questions': current_questions,
            'total_questions': len(all_questions),
            'current_category': None,
            'categories': formatted_categories
        })

        

    @app.route('/questions/<int:question_id>', methods=['DELETE'])
    def delete_question(question_id):
        question = db.session.get(Question, question_id)

        if question is None:
            abort(404)

        question.delete()

        return jsonify({
            'success': True,
            'deleted': question_id
        })


    @app.route('/questions', methods=['POST'])
    def create_or_search_questions():
        body = request.get_json(silent=True)

        if body is None:
            abort(400)

        search_term = body.get("searchTerm")
        if search_term is not None:
            questions = Question.query.filter(
                Question.question.ilike(f"%{search_term}%")
            ).order_by(Question.id).all()
            formatted_questions = [q.format() for q in questions]

            return jsonify({
                "success": True,
                "questions": formatted_questions,
                "total_questions": len(formatted_questions),
                "current_category": None,
            })

        question = body.get('question')
        answer = body.get('answer')
        category = body.get('category')
        difficulty = body.get('difficulty')

        if not all([question, answer, category, difficulty]):
            abort(400)

        try:
            new_question = Question(question, answer, category, difficulty)
            new_question.insert()
            created_id = new_question.id
        except Exception:
            db.session.rollback()
            abort(422)
        finally:
            db.session.close()

        return jsonify({
            'success': True,
            'created': created_id
        })




    @app.route("/categories/<int:category_id>/questions")
    def get_category_questions(category_id):
        category = db.session.get(Category, category_id)
        if category is None:
            abort(404)

        questions = Question.query.filter(Question.category == category_id).order_by(Question.id).all()
        formatted_questions = [q.format() for q in questions]
        return jsonify({
            "success": True,
            "questions": formatted_questions,
            "total_questions": len(formatted_questions),
            "current_category": category.type
        })


    @app.route('/quizzes', methods=['POST'])
    def play_quiz():
        body = request.get_json(silent=True)
        if body is None:
            abort(400)

        previous_questions = body.get('previous_questions', [])
        quiz_category = body.get('quiz_category', {})
        category_id = quiz_category.get('id')

        query = Question.query
        if category_id and int(category_id) != 0:
            query = query.filter(Question.category == int(category_id))

        if previous_questions:
            query = query.filter(Question.id.notin_(previous_questions))

        available_questions = query.order_by(Question.id).all()
        next_question = random.choice(available_questions).format() if available_questions else None

        return jsonify({
            'success': True,
            'question': next_question
        })

    @app.errorhandler(400)
    def bad_request(error):
        return jsonify({
            'success': False,
            'error': 400,
            'message': 'bad request'
        }), 400

    @app.errorhandler(404)
    def not_found(error):
        return jsonify({
            'success': False,
            'error': 404,
            'message': 'resource not found'
        }), 404

    @app.errorhandler(422)
    def unprocessable(error):
        return jsonify({
            'success': False,
            'error': 422,
            'message': 'unprocessable'
        }), 422

    @app.errorhandler(500)
    def server_error(error):
        return jsonify({
            'success': False,
            'error': 500,
            'message': 'internal server error'
        }), 500

    return app
