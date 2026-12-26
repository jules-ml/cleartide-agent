# ClearTide | Legal Recruiting

A guided South Florida recruiting demo. All 45 profiles, directory references and contact checks are fictional. Use only sample information. This version uses local filters and editable templates. It has no email transport, live directory connection, API key, or AI model dependency.

## Run locally

Use Python 3.12 in a clean virtual environment.

```sh
python -m pip install -r requirements.txt
streamlit run app.py
```

For Streamlit Community Cloud choose the legal-recruiting branch and app.py. Create a separate app so other deployments stay unchanged.

## Walkthrough

1. Leave the default search at personal injury in South Florida with 5–15 years admitted. Ten profiles match. The optional ChatGPT lesson uses a fictional profile to teach prompting.
2. Build the list, select Elena Brooks and David Mercer, then review drafts. Try a shorter tone or edit the message.
3. Approve Elena and skip David. Only Elena should appear in the queue. Reopen her draft for editing to see approval removed. Approve again and confirm the simulation.
4. Review the timestamped log, record a sample reply, adjust search volume and review time, and export the report. All time savings are illustrative and should be tested on a real workflow before use.
5. Start over clears this session. Browser reloads can also reset the demo. CSV exports remain on the device.

The browser component mirrors its activity to Streamlit session state. The demo is for training only. Its controls simulate review and approval. Any production integration would need authenticated reviewers, server-side enforcement, validated sources and contact permissions, and a durable record of the exact approved message.
