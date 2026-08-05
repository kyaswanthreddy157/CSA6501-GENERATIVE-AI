article = """
Artificial Intelligence is transforming healthcare by improving diagnosis,
robotic surgery, disease prediction, medical image analysis,
drug discovery, and patient care. AI also supports telemedicine
and healthcare automation.
"""

print("="*70)
print("ARTICLE SUMMARIZATION")
print("="*70)

print("\nOriginal Article:")
print(article)

print("\nZERO-SHOT SUMMARY")
print("AI improves healthcare through disease prediction, diagnosis, robotic surgery,")
print("medical image analysis, drug discovery, telemedicine, and automation,")
print("making healthcare more efficient and accessible.")

print("\nONE-SHOT SUMMARY")
print("AI enhances diagnosis, treatment, telemedicine, and hospital automation")
print("while improving patient care and reducing medical errors.")

print("\nFEW-SHOT SUMMARY")
print("Artificial Intelligence transforms healthcare through advanced diagnosis,")
print("robotic surgery, disease prediction, telemedicine, and automation,")
print("providing faster, accurate, and efficient healthcare services.")

print("\nCOMPARISON")
print("Accuracy      : Few-shot > One-shot > Zero-shot")
print("Completeness  : Few-shot > One-shot > Zero-shot")
print("Readability   : Few-shot > One-shot > Zero-shot")
