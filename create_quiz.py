from googleapiclient.discovery import build
from google.oauth2 import service_account

# ----------------------------
#  CONFIG
# ----------------------------
SCOPES = [
    'https://www.googleapis.com/auth/forms.body',
    'https://www.googleapis.com/auth/forms.body.readonly'
]
SERVICE_ACCOUNT_FILE = 'pro-test-460608-db852a1e1745.json'  # Your service account JSON
FORM_ID = '1_eVGmn6_6LDke1QEW4nqfAGdHI1SJjhBduQ2A_ktTow'     # Your existing form ID

# Quiz data: category → [(statement, correct_answer), ...]
QUIZ_DATA = {
    # --- LLM ---
    "LLM": [
        ("N-gram models use word patterns to guess the next word.", "True"),
        ("N-gram models cannot understand connections between words far apart due to their limited window size.", "False"),
        ("Yoshua Bengio’s model used word embeddings, not one-hot vectors.", "True"),
        ("Word embeddings help models see that “cat” and “dog” are similar.", "True"),
        ("In embeddings, “cat” is closer to “dog” than to “banana.”", "True"),
        ("Bengio’s model used a neural network to predict the next word.", "True"),
        ("Tokens can be words, subwords, or punctuation, not always full words.", "True"),
        ("Recurrent Neural Networks (RNNs) process words one at a time.", "True"),
        ("RNNs can struggle with long sentences due to vanishing or exploding gradients.", "True"),
        ("LSTM networks use gates to remember important information.", "True"),
        ("Transformers use self-attention, not recurrence, to process text.", "True"),
        ("Self-attention helps models focus on important words.", "True"),
        ("BERT looks at words on both sides of a token (bidirectional).", "True"),
        ("GPT models are good for generating text, like stories.", "True"),
        ("T5 turns all language tasks into text-to-text problems.", "True"),
        ("LLaMA models have restrictions for commercial use.", "False"),
        ("Pre-training teaches general language skills.", "True"),
        ("Hallucination means making up wrong but believable answers.", "True"),
        ("Language models are often hard to understand and explain.", "True"),
        ("GPT-3 needed a lot of computer power to train.", "True"),
        ("Claude models are built to be safe and careful.", "True"),
        ("Prompt engineering means writing clear instructions.", "True"),
        ("Zero-shot prompting does not use examples, only instructions.", "True"),
        ("RAG uses external information to improve answers.", "True"),
        ("Full fine-tuning changes all of a model’s parameters.", "True"),
    ],
    # --- Flutter/Dart ---
    "Flutter/Dart": [
        ("Flutter is an open-source UI software development kit created by Google.", "True"),
        ("Flutter can develop applications for Android, iOS, Linux, Mac, Windows, web, and Google Fuchsia.", "True"),
        ("Flutter was first launched by Google in 2017.", "True"),
        ("Flutter was initially called 'Sky' and ran only on Android.", "True"),
        ("Flutter allows developers to write one codebase for multiple platforms.", "True"),
        ("Hot reload lets developers see changes instantly without restarting the app.", "True"),
        ("Flutter compiles to native ARM code, not JavaScript, for better performance.", "True"),
        ("Flutter uses the Skia graphics engine for rendering.", "True"),
        ("Flutter provides pre-designed widgets for Material Design and Cupertino styles.", "True"),
        ("The lib/ folder contains the main Dart code, not Android-specific code.", "True"),
        ("The pubspec.yaml file manages dependencies and assets in a Flutter project.", "True"),
        ("The main.dart file is the entry point of a Flutter application.", "True"),
        ("Dart is a programming language developed by Google, not Microsoft.", "True"),
        ("Dart was introduced by Google in 2011.", "True"),
        ("Variables declared with var in Dart are mutable and can change their value.", "True"),
        ("A final variable in Dart can only be set once.", "True"),
        ("A const variable in Dart must have its value known at compile-time.", "True"),
        ("In Dart, a class is a blueprint for creating objects.", "True"),
        ("Objects in Dart occupy memory when created.", "True"),
        ("A default constructor is automatically provided if no constructor is defined.", "True"),
        ("Polymorphism allows different classes to be treated as instances of the same class.", "True"),
        ("Abstract classes in Dart cannot be instantiated directly.", "True"),
        ("In Dart, any class can act as an interface.", "True"),
        ("Mixins in Dart allow classes to share functionality without inheritance.", "True"),
        ("Encapsulation in Dart uses underscores to make properties private.", "True"),
    ],
    # --- Django ---
    "Django": [
        ("Django was created by developers at the Lawrence Journal-World, not Microsoft.", "True"),
        ("Django was first released as open-source in 2005.", "True"),
        ("Django’s philosophy is 'The web framework for perfectionists with deadlines.'", "True"),
        ("Django includes a built-in authentication system.", "True"),
        ("Django follows the MTV (Model-Template-View) architecture, which is similar but not identical to MVC.", "True"),
        ("A Model defines the structure of database tables in Django.", "True"),
        ("Templates handle the presentation of data, like HTML pages.", "True"),
        ("Views process HTTP requests and return responses.", "True"),
        ("The URL dispatcher connects URLs to views.", "True"),
        ("Django’s admin interface is auto-generated for models.", "True"),
        ("The settings.py file configures databases, apps, and more.", "True"),
        ("Django’s ORM allows working with databases using Python instead of SQL.", "True"),
        ("A Django model corresponds to a single database table.", "True"),
        ("CharField is used for storing short text.", "True"),
        ("A ForeignKey represents a many-to-one relationship.", "True"),
        ("Migrations track model changes and update the database.", "True"),
        ("QuerySets are used to retrieve data from the database.", "True"),
        ("Django supports both Function-Based Views (FBVs) and Class-Based Views (CBVs).", "True"),
        ("Class-Based Views are useful for reusable CRUD pages.", "True"),
        ("The urls.py file defines URL patterns.", "True"),
        ("Path converters extract dynamic parts of a URL.", "True"),
        ("The get_object_or_404 shortcut returns a 404 error if an object is not found.", "True"),
        ("Django templates use Django Template Language (DTL), not direct Python code.", "True"),
        ("JsonResponse is used to return JSON data.", "True"),
        ("Django is a Python web framework for building websites quickly.", "True"),
    ],
    # --- Swift ---
    "Swift": [
        ("A let constant cannot be modified after it is set.", "True"),
        ("Swift is a statically-typed language that supports type inference.", "True"),
        ("Swift can infer the type of a variable based on its assigned value.", "True"),
        ("Functions in Swift do not always require a return type (e.g., Void functions).", "True"),
        ("The add function can take parameters like a: Int and b: Int.", "True"),
        ("Arrays in Swift store values of the same type.", "True"),
        ("Dictionaries in Swift store key-value pairs.", "True"),
        ("Sets in Swift cannot have duplicate elements.", "True"),
        ("An optional can hold either a value or nil.", "True"),
        ("Force unwrapping with ! crashes if the value is nil.", "True"),
        ("The if let syntax is used for optional binding.", "True"),
        ("The nil-coalescing operator ?? provides a default value if an optional is nil.", "True"),
        ("Swift supports OOP, Protocol-Oriented Programming (POP), and Functional Programming.", "True"),
        ("POP emphasizes protocols over class inheritance.", "True"),
        ("Structs are value types and are copied when assigned.", "True"),
        ("Classes are reference types, not value types.", "True"),
        ("Structs in Swift cannot inherit from other structs.", "True"),
        ("Protocols define a blueprint of methods and properties.", "True"),
        ("Extensions cannot add stored properties, only computed properties and methods.", "True"),
        ("Protocol extensions provide default implementations for protocol methods.", "True"),
        ("Inheritance is supported only for classes, not structs.", "True"),
        ("Composition uses protocols to combine behaviors without inheritance.", "True"),
        ("Functional Programming favors immutable data to avoid side effects.", "True"),
        ("The private access control limits access to the same enclosing scope.", "True"),
        ("In Swift, var is used to declare variables that can change.", "True"),
    ]
}

# ----------------------------
#  GOOGLE FORMS UPDATE
# ----------------------------
def main():
    print("Setting up credentials...")
    creds = service_account.Credentials.from_service_account_file(SERVICE_ACCOUNT_FILE, scopes=SCOPES)
    
    print("Building service...")
    service = build('forms', 'v1', credentials=creds)

    requests = []
    for category, questions in QUIZ_DATA.items():
        # Add category as a section
        requests.append({
            "createItem": {
                "item": {"title": category, "description": "", "pageBreakItem": {}},
                "location": {"index": len(requests)}
            }
        })
        # Add each question
        for statement, answer in questions:
            requests.append({
                "createItem": {
                    "item": {
                        "title": statement,
                        "questionItem": {
                            "question": {
                                "required": True,
                                "choiceQuestion": {
                                    "type": "RADIO",
                                    "options": [{"value": "True"}, {"value": "False"}],
                                    "shuffle": False
                                },
                                "grading": {
                                    "pointValue": 1,
                                    "correctAnswers": {"answers": [{"value": answer}]}
                                }
                            }
                        }
                    },
                    "location": {"index": len(requests)}
                }
            })

    print("Updating the existing form...")
    service.forms().batchUpdate(formId=FORM_ID, body={"requests": requests}).execute()

    print(f"✅ Quiz updated: https://docs.google.com/forms/d/{FORM_ID}/edit")

if __name__ == '__main__':
    main()
