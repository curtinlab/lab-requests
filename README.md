# Curtin Lab requests

Order requests for the [Curtin Lab inventory](https://curtinlab.github.io/lab-inventory/), Oregon State University.

**To reorder something:** find it on the [inventory site](https://curtinlab.github.io/lab-inventory/), open it, and click **Request reorder**. The form opens here with the item filled in.

**To ask for something new:** [Request a new chemical](../../issues/new?template=new-chemical.yml) · [Request a new supply](../../issues/new?template=new-supply.yml)

**What happens next:** within about a minute your request is added to the lab's order list, and this issue becomes the order's issue. Chris gets one email, and the issue is updated when the item is ordered and when it arrives.

**When it arrives:** whoever puts it away clicks **Receive** (in the order's issue, or on the item on the inventory site) and fills in how many and where it went. That adds it to the stock and closes the order. A new item gets its inventory ID to write on the label.

**Other buttons on each item on the site:**
- **🫙 Used up / can't find**: it's empty (stock set to 0), almost empty (a LOW badge), or not where the inventory says (a CAN'T FIND badge). Tick *Also request a reorder* to order more.
- **⚠️ Report a problem**: the location, amount or label is wrong, or a strain tube is missing or didn't grow. This goes to Chris to fix.

**To log new research samples** in a freezer: [Submit a sample](../../issues/new?template=sample.yml). The reply gives its inventory ID for the label.

**Who can file:** anyone can open an issue, but only people on the lab's list are added. If you're in the lab, ask Chris to add your GitHub username.

> ⚠️ **This repo is public.** Anyone can read these issues. Don't put anything private in a request: no grant or account numbers, prices, personal details, or unpublished project details.

The inventory data and the scripts that act on these requests live in a private repo. This repo only holds the forms and a relay that passes each new issue and comment on to it.

The Receive form's list of valid locations is updated daily from the inventory's Locations sheet (`tools/update_locations.py`, run by `.github/workflows/update-locations.yml`).
