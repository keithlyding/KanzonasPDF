# Code signing policy

From version 1.17.16 on, KanzonasPDF's Windows downloads are **code-signed** with a Public
Trust certificate from Microsoft's Azure Artifact Signing, issued to Keith Lyding (the
publisher Windows shows).

- What is signed: the Windows program (`KanzonasPDF.exe`), its Explorer add-on
  (`KanzonasPDFShell.dll`) and the installer (`KanzonasPDF-v<version>-setup.exe`). The
  portable download (`KanzonasPDF-portable.zip`) and the PortableApps.com package carry the
  same signed program; the PortableApps.com package's own launcher and installer are not signed.
- Signing happens only in the automated GitHub Actions build
  (`.github/workflows/build-windows.yml`), never on a developer's own computer, and only for
  builds of `main` and of release tags, after the build's tests pass. The build signs in to Azure
  with a short-lived GitHub token (no stored password or key), and the certificate's private key
  never leaves Microsoft's service. Every signature is timestamped and checked by the build.
- Every release also lists the SHA-256 checksum of each download (in the release notes and in
  `SHA256SUMS.txt`), so a download can be checked against what the build produced.
- Windows SmartScreen may still warn for a while after signing starts, until Windows has seen
  enough people run the program safely; the README says what that means and when it's safe to
  continue.

Versions before 1.17.16 are not signed. A free certificate from the SignPath Foundation was
applied for and declined (the project was too new).

## Team roles

- **Committers and reviewers:** [@keithlyding](https://github.com/keithlyding) (project owner).
  Some changes are prepared with AI coding assistants. Every change goes through a pull request
  to `main` and must pass the automated Windows and Linux builds (unit tests and the program's self-test)
  before it is merged.
- **Approvers:** [@keithlyding](https://github.com/keithlyding). Every release is approved by
  the owner before it is signed and published.

## Privacy policy

This program will not transfer any information to other networked systems unless specifically
requested by the user or the person installing or operating it, with these exceptions, which
the user controls:

- **Update check:** with Help > *Check for updates automatically* ticked (the default), the
  program asks GitHub (api.github.com) for the list of KanzonasPDF releases the first time it is
  opened each day, and at 8 AM if it is open then.
  No document or personal information is sent. Untick it to turn the check off; Help > *Check
  for updates* then asks only when you choose it.
- **Updates:** a new version is downloaded from GitHub only when you choose *Update now*.
- **Timestamps:** when you choose to timestamp a document or a signature, a fingerprint (hash)
  of the document is sent to a public timestamp server (DigiCert, Sectigo or FreeTSA). The
  document itself is not sent.
- **Links:** web and email links in a PDF open in your browser or email program only after the
  program asks you.

Text recognition (OCR), conversion, signing and every other feature work entirely on your
computer. Third-party services named above have their own privacy policies:
[GitHub](https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement),
[DigiCert](https://www.digicert.com/digicert-privacy-policy),
[Sectigo](https://www.sectigo.com/privacy-policy), [FreeTSA](https://freetsa.org).
