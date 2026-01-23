# Transport Delivery Information System

This is a Django-based information system for managing transport deliveries, including clients, expeditions, drivers, and invoicing.

## Prerequisites

- Python 3.12 or higher

## Installation & Setup

Follow these steps to set up the project locally.

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/ahmedyacinekhe/transport-delivery-information-system
    cd transport-delivery-information-system
    ```

2.  **Create and activate a virtual environment:**
    ```bash
    # Linux/macOS
    python3 -m venv virtualEnv
    source virtualEnv/bin/activate

    # Windows
    python -m venv virtualEnv
    .\virtualEnv\Scripts\activate
    ```

3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Apply database migrations:**
    ```bash
    cd transportDelivery
    python manage.py migrate
    ```

5.  **Run the development server:**
    ```bash
    python manage.py runserver
    ```

6.  **Access the application:**
    Open your browser and navigate to `http://127.0.0.1:8000/`.
