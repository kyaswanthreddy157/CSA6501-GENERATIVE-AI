print("="*70)
print("LEAVE EMAIL GENERATION")
print("="*70)

print("\nZERO-SHOT")

print("""
Subject: Leave Request

Dear Sir/Madam,

I am feeling unwell due to illness. Kindly grant me leave for one day.
I will resume work once I recover.

Thank you.

Yours sincerely,
ABC
""")

print("="*70)

print("ONE-SHOT")

print("""
Example:
Request leave for a family function.

Now request leave due to illness.

Subject: Sick Leave Request

Dear Manager,

I am suffering from fever and unable to attend work today.
Kindly approve my leave.

Thank you.

Regards,
ABC
""")

print("="*70)

print("FEW-SHOT")

print("""
Subject: Medical Leave Request

Dear Sir,

I am experiencing health issues and my doctor has advised me to take rest.
Therefore, I request leave for two days. I will complete all pending work
after returning.

Thank you for your understanding.

Regards,
ABC
""")

print("\nComparison")
print("Tone         : Few-shot is more professional")
print("Grammar      : Few-shot is better")
print("Formatting   : Few-shot is well structured")
print("Completeness : Few-shot is the best")
