# Property CRM

A simple Django-based CRM for property selling.

## Setup

1.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```

2.  Create a `.env` file with the following variables:
    ```
    SECRET_KEY=your-secret-key
    DEBUG=True
    ```

3.  Run migrations:
    ```bash
    python manage.py migrate
    ```

4.  Run the development server:
    ```bash
    python manage.py runserver
    ```

## Features

-   **Property List:** View a list of properties with prices.
-   **Accessible Delete Button:** Each property has a delete button with a descriptive `aria-label` and tooltip for better accessibility.
