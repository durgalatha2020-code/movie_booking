# Student Database & AI Chatbot

A FastAPI web application for managing student records with an integrated AI chatbot powered by OpenAI.

## Features

- **Student Management**: Create, read, update, and delete student records
- **AI Chatbot**: Ask questions about students using natural language
- **Database**: MySQL for persistent data storage
- **Responsive UI**: Modern web interface with real-time chat

## Prerequisites

- Python 3.8+
- MySQL Server
- OpenAI API Key
- Git

## Installation

### 1. Clone the repository
```bash
git clone https://github.com/durgalatha2020-code/movie_booking.git
cd movie_booking
```

### 2. Create virtual environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirement.txt
```

### 4. Setup environment variables
Copy `.env.example` to `.env` and configure:
```bash
cp .env.example .env
```

Edit `.env` with your configuration:
```
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_HOST=localhost
DB_NAME=bookstore
OPENAI_API_KEY=your_openai_api_key
```

### 5. Create database
```bash
mysql -u root -p
CREATE DATABASE bookstore;
EXIT;
```

### 6. Run the application
```bash
uvicorn main1:app --reload
```

Visit `http://127.0.0.1:8000` in your browser.

## API Endpoints

### Student Management
- `GET /` - Home page with student list
- `POST /students/form` - Create student (form)
- `GET /students` - Get all students (JSON)
- `GET /students/{id}` - Get student by ID
- `POST /students/edit/{id}` - Update student (form)
- `GET /delete/{id}` - Delete student

### Chatbot
- `POST /chat-mini` - Chat with AI about students

## Project Structure
```
.
├── main.py              # CRUD operations version
├── main1.py             # CRUD + AI Chatbot version
├── requirement.txt      # Python dependencies
├── .env.example         # Environment variables template
├── .gitignore          # Git ignore rules
├── static/             # Static files
│   └── style.css
└── templates/          # HTML templates
    └── index.html
```

## Usage Examples

### Adding a Student
1. Navigate to "Student Management" section
2. Fill in student details (Name, Age, Department, Marks)
3. Click "➕ Add Student"

### Chatting with AI
1. Go to "Ask About Students" section
2. Type a question like:
   - "Who is the top student?"
   - "What's the average marks?"
   - "How many students in CS?"
3. Click Send to get AI-powered responses

## Troubleshooting

### Database Connection Error
- Ensure MySQL is running
- Check credentials in `.env` file
- Verify database exists

### OpenAI API Error
- Verify `OPENAI_API_KEY` is set in `.env`
- Check API key validity and quota

### Module Not Found
- Ensure virtual environment is activated
- Run `pip install -r requirement.txt` again

## License

This project is open source and available under the MIT License.

## Author

Created for student database management and AI integration.
