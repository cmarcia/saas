# 🚀 Business Idea Generator (AI Agents Edition)

A professional-grade, full-stack application that leverages Artificial Intelligence to generate innovative business concepts for AI Agents. This project features a high-performance **Next.js** frontend coupled with a **FastAPI** Python backend, optimized for real-time streaming using Server-Sent Events (SSE).

---

## 📋 Project Overview

The **Business Idea Generator** is designed for entrepreneurs and developers seeking inspiration in the rapidly evolving AI landscape. By utilizing OpenAI's `gpt-4o-mini` model, the application provides structured, detailed business proposals including:
- **Headings & Sub-headings** for clear organization.
- **Bullet points** for actionable insights.
- **Real-time streaming** for an "instant-response" user experience.

---

## 🛠 Tech Stack

### Frontend
- **Framework**: [Next.js 15+](https://nextjs.org/) (Pages Router)
- **Styling**: [Tailwind CSS 4.0](https://tailwindcss.com/)
- **Markdown Rendering**: `react-markdown` with GFM support.
- **Real-time Communication**: EventSource (SSE).

### Backend
- **Framework**: [FastAPI](https://fastapi.tiangolo.com/) (Python 3.9+)
- **AI Integration**: [OpenAI SDK](https://github.com/openai/openai-python)
- **Deployment Strategy**: Vercel Serverless Functions.

---

## ⚙️ Prerequisites

Before you begin, ensure you have the following installed:
- [Node.js](https://nodejs.org/) (v18.0 or higher)
- [Python](https://www.python.org/) (v3.9 or higher)
- An active [OpenAI API Key](https://platform.openai.com/api-keys).

---

## 🚀 Installation & Setup

### 1. Clone the Repository
```bash
git clone <your-repo-url>
cd saas
```

### 2. Frontend Configuration
Install Node.js dependencies:
```bash
npm install
```

### 3. Backend Configuration
It is recommended to use a virtual environment for Python:
```bash
# Create a virtual environment
python -m venv venv

# Activate it
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install Python requirements
pip install -r api/requirements.txt
```

### 4. Environment Variables
Create a `.env.local` file in the root directory and add your OpenAI API key:
```env
OPENAI_API_KEY=your_sk_key_here
```
*Note: For Vercel deployment, add this key in the Vercel Project Settings.*

---

## 🖥 Local Development

To run the project locally, you can use the Vercel CLI (recommended for full-stack Next.js + Python apps):

```bash
# Install Vercel CLI if you haven't
npm i -g vercel

# Run the development environment
vercel dev
```

The application will be available at `http://localhost:3000`.

---

## 🚢 Deployment

This project is optimized for **Vercel**. 

1. Push your code to a Git repository (GitHub, GitLab, Bitbucket).
2. Connect your repository to Vercel.
3. Configure the `OPENAI_API_KEY` in the **Environment Variables** section.
4. Vercel will automatically detect the `api/` directory and deploy the Python functions alongside the Next.js frontend.

---

## 📁 Project Structure

```text
├── api/                # Python FastAPI Backend
│   ├── index.py        # Main API logic (SSE & OpenAI)
│   └── requirements.txt # Python dependencies
├── pages/              # Next.js Pages & Frontend Logic
│   ├── index.tsx       # Main UI & SSE Client
│   └── _app.tsx        # App initialization
├── public/             # Static assets
├── styles/             # Global CSS & Tailwind configuration
└── next.config.ts      # Next.js configuration
```

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request or open an issue for any bugs or feature requests.

---

## 📄 License

This project is licensed under the MIT License.
