# 🤖 Projet IA Multi-Agents : Architecture Micro-Services

Bienvenue dans ce projet d'intelligence artificielle locale ! Ce dépôt contient une architecture complète où plusieurs agents IA communiquent entre eux pour router, analyser et répondre aux questions de l'utilisateur.

## 🧠 Comment ça marche ?

Le système repose sur un réseau de 3 composants indépendants (micro-services) qui communiquent via des API REST :

1. **Le Chef d'Orchestre (Supervisor Agent - Port 8002) :** C'est la porte d'entrée unique du système. Il analyse dynamiquement l'intention de la question de l'utilisateur avec un LLM et décide à quel agent spécialiste déléguer la tâche.
2. **Le Bibliothécaire (RAG Agent - Port 8000) :** Spécialisé dans la recherche documentaire. Il s'appuie sur une base de données vectorielle (ChromaDB) pour extraire le contexte des documents uploadés et formuler une réponse précise.
3. **Le Généraliste (Direct Agent - Port 8003) :** Il répond aux questions conversationnelles ou de culture générale en utilisant directement ses propres connaissances (modèle Llama 3.2 local), sans recherche de documents.

## Comment lancer le projet ?

**Prérequis :** Avoir `Docker` lancé en arrière-plan et `uv` (gestionnaire de paquets Python) installé.

La méthode la plus simple pour tout démarrer est d'utiliser le script d'automatisation inclus :
1. Clonez ce dépôt sur votre machine.
2. Double-cliquez sur le script **`start_all.bat`**.
3. Laissez les fenêtres de terminal s'ouvrir : le script va allumer la base de données et lancer les 3 serveurs automatiquement.

## Comment tester ?

Une fois les serveurs lancés, ouvrez votre navigateur et accédez à l'interface du Superviseur :
👉 **http://localhost:8002/docs**

Déroulez la route `POST /ask`, cliquez sur *Try it out* et posez vos questions !

*Exemple pour tester la route RAG (Document) :*
```json
{
  "question": "Que dit le document sur le projet Artemis-V ?",
  "thread_id": "test1"
}
