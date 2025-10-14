from flask import Flask, request, jsonify
from flask_cors import CORS
import os
from rag_engine import RAGEngine  # Only need RAG engine now
import logging

app = Flask(__name__)
CORS(app)

# Initialize only RAG engine
rag_engine = RAGEngine()

@app.route('/api/upload', methods=['POST'])
def upload_documents():
    try:
        if 'files' not in request.files:
            return jsonify({"error": "No files provided"}), 400
        
        files = request.files.getlist('files')
        saved_files = []
        
        for file in files:
            if file.filename:
                os.makedirs('uploads', exist_ok=True)
                file_path = os.path.join('uploads', file.filename)
                file.save(file_path)
                saved_files.append(file_path)

        # Simply add documents to RAG engine
        rag_engine.add_documents(saved_files)
        
        return jsonify({
            "message": f"Successfully processed {len(saved_files)} documents",
            "files": saved_files
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/search', methods=['POST'])
def search_documents():
    try:
        data = request.get_json()
        query = data.get('query', '').strip()
        
        if not query:
            return jsonify({"error": "Query is required"}), 400

        # Get answer directly from Gemini
        result = rag_engine.get_answer(query)
        return jsonify(result)

    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({"status": "healthy"})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)