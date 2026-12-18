
# Event Registration Insight - Test Log

## Test Cases

| No. | Test Case | Expected Result |
|---|---|---|
| 1 | Upload valid CSV | Dataset uploaded successfully |
| 2 | Upload empty CSV | Clear error message |
| 3 | Upload CSV with missing columns | Missing columns warning |
| 4 | Check total registrations | Correct count displayed |
| 5 | Check attendance rate | Correct percentage displayed |
| 6 | Check average feedback | Correct average displayed |
| 7 | Department with one registration | No calculation error |
| 8 | Zero attendees | Attendance rate displayed as 0% |
| 9 | Generate AI email draft | Email draft generated |
| 10 | Fill name and event placeholders | Both placeholders replaced |

## Prompt Improvement

Original prompt: Generate a professional email.

Improved prompt: Generate a professional and friendly email using exactly {name} and {event}. Do not invent personal details. Return only the email draft.

## Retesting

Record the actual result after testing the improved prompt.
