# Manual Test Cases

| ID | Test | Input | Expected behaviour |
|---|---|---|---|
| TC01 | Register | New username + password >= 8 chars | Account created |
| TC02 | Duplicate registration | Existing username | Duplicate warning |
| TC03 | Invalid login | Wrong password | Access denied |
| TC04 | Valid login | Correct credentials | Dashboard opens |
| TC05 | Missing answer | Empty answer | Validation warning |
| TC06 | Missing evidence | Empty evidence | Validation warning |
| TC07 | Baseline analysis | Answer + evidence | Claim results with TF-IDF score |
| TC08 | History | Previously analyzed claim | Saved record is displayed |
| TC09 | CSV export | Results table | CSV download is offered |
| TC10 | Logout | Click Logout | Login screen returns |
| TC11 | NLI model unavailable | Model load error | Clear error; baseline remains available |
