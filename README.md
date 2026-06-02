To clone the repository and set up your virtual environment, copy and paste the respective bash cmd by operating system into terminal:


Windows

'''
git clone https://github.com/Fai-1618/anime-vector-embbed.git

cd anime-clustering-engine

python -m venv .venv

.venv\Scripts\activate

pip install -r requirements.txt
'''

MacOs

'''
git clone https://github.com/Fai-1618/anime-vector-embbed.git

cd anime-vector-embbed

python -m venv .venv

source .venv/bin/activate

pip install -r requirements.txt
'''

Then run:

'''
python master_pipeline.py
,,,

(Calculates the embeddings, runs the PCA/K-Means math, and launches the Plotly 3D spatial map in your browser.

Also outputs cluster info.)

,,,
python search.py
,,,

(Finds top ten most similiar anime by cos similarity)
