\# Step 1 - Interrupt Handler (quick test)



Files:

\- interrupt\_handler.py : main handler class

\- simulate\_transcription.py : test simulation script



How to run:

1\. Activate venv (if not active):

&nbsp;  .venv\\Scripts\\Activate.ps1



2\. Run:

&nbsp;  python simulate\_transcription.py



Expected output:

\- IGNORED logs for low-confidence filler while agent speaks.

\- INTERRUPTION logs and FakeAgent.stop\_tts calls for valid interruptions.

\- NORMAL logs when agent is not speaking.



