# Simple Expert System: Disease Diagnosis
# Author: ChatGPT (GPT-5)

print("🤖 Welcome to the Basic Disease Diagnosis Expert System!")
print("Please answer the following questions with 'yes' or 'no'.")

# Collect symptoms from user
fever = input("Do you have a fever? ").strip().lower()
cough = input("Do you have a cough? ").strip().lower()
sore_throat = input("Do you have a sore throat? ").strip().lower()
runny_nose = input("Do you have a runny nose? ").strip().lower()
headache = input("Do you have a headache? ").strip().lower()
body_pain = input("Do you have body pain? ").strip().lower()

# Rule-based decision making
if fever == "yes" and cough == "yes" and sore_throat == "yes":
    print("\n💡 Possible Diagnosis: You may have the Flu.")
    print("👉 Advice: Get plenty of rest, drink fluids, and consult a doctor if it worsens.")
elif runny_nose == "yes" and sore_throat == "yes" and fever == "no":
    print("\n💡 Possible Diagnosis: You may have the Common Cold.")
    print("👉 Advice: Stay warm, drink warm fluids, and rest.")
elif headache == "yes" and body_pain == "yes" and fever == "yes":
    print("\n💡 Possible Diagnosis: You may have Dengue or Viral Fever.")
    print("👉 Advice: Consult a doctor immediately for proper testing.")
elif sore_throat == "yes" and fever == "yes" and cough == "no":
    print("\n💡 Possible Diagnosis: You may have a Throat Infection.")
    print("👉 Advice: Drink warm liquids and consult a doctor if pain continues.")
else:
    print("\n🤔 Sorry, I couldn't identify your condition.")
    print("👉 Please consult a medical professional for accurate diagnosis.")
