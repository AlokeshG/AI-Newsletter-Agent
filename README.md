# 🤖 AI Newsletter Agent

An AI-powered newsletter generation system that automatically searches for the latest AI news, summarizes articles, generates a professional newsletter, reviews it using AI, and saves the final output as an HTML file.

---

## 📌 Project Overview

The AI Newsletter Agent automates the process of creating a weekly AI newsletter.

Instead of manually searching for news and writing summaries, the application uses AI to:

- Search the latest AI news
- Summarize multiple articles
- Generate a professional newsletter
- Review and improve the newsletter
- Save the final newsletter as an HTML file

The project uses LangGraph to orchestrate the complete AI workflow.

---

## 🚀 Features

- 🔍 Search latest AI news using NewsAPI
- 🤖 AI-powered article summarization with Gemini
- 📰 Automatic newsletter generation
- ✅ AI review and refinement
- 💾 Save newsletter as HTML
- ⚡ LangGraph workflow automation
- 🌐 Flask backend API
- 🎨 React frontend
- 📱 Responsive UI

---

## 🛠 Tech Stack

### Frontend

- React.js
- Vite
- CSS

### Backend

- Python
- Flask
- LangGraph

### APIs

- Gemini API
- NewsAPI

### Libraries

- python-dotenv
- requests
- google-genai
- langgraph

---

## 📂 Project Structure

```
newsletter-agent/
│
├── backend/
│   ├── tools/
│   ├── output/
│   ├── graph.py
│   ├── app.py
│   ├── run.py
│   └── .env
│
├── frontend/
│   ├── src/
│   ├── package.json
│   └── vite.config.js
│
└── README.md
```

---

## ⚙️ Installation

### Clone the repository

```bash
git clone <repository-url>
```

### Backend

```bash
cd backend

pip install -r requirements.txt
```

Create a `.env` file:

```env
GEMINI_API_KEY=your_gemini_key
NEWS_API_KEY=your_newsapi_key
```

Run the backend:

```bash
python app.py
```

---

### Frontend

```bash
cd frontend

npm install

npm run dev
```

Open:

```
http://localhost:5173
```

---

## ▶️ How It Works

1. User clicks **Generate Newsletter**
2. Backend fetches latest AI news
3. Gemini summarizes the articles
4. AI generates a professional newsletter
5. AI reviews and improves the newsletter
6. Final newsletter is displayed on the frontend
7. Newsletter is saved as an HTML file

---

## 📷 Screenshots

### Home Page

![Home](screenshots/home.png)

### Generated Newsletter

![Newsletter](screenshots/newsletter.png)

### HTML Output

## 🔮 Future Improvements

- PDF export
- Email newsletter delivery
- Dark mode
- User authentication
- Newsletter history
- Scheduled newsletter generation
- Cloud deployment

---

## 👨‍💻 Author

**Alokesh Ghosh**

B.Tech CSE (AI & ML)

University of Engineering & Management, Jaipur

GitHub: https://github.com/AlokeshG

LinkedIn: https://www.linkedin.com/in/alokesh-ghosh-890791264/

Vercel-app: https://ai-newsletter-agent-git-main-alokesh.vercel.app/
