<h1 align="center">☁️ OCI Multi-Tenancy Cleanup Automation</h1>

<p align="center">
  <em>A Python-based automation recipe using Oracle Cloud Infrastructure (OCI) SDK to safely delete resources and their dependencies across multiple tenancies.</em>
</p>

---

<h2>📌 Overview</h2>

Managing resources across multiple Oracle Cloud Infrastructure (OCI) tenancies can quickly become **time-consuming** and **error-prone**.  
This repository provides a **Python automation script** that leverages the official **OCI Python SDK** to perform **safe and ordered cleanup of resources** in one or more OCI tenancies.

It is designed for:
- **Sandbox cleanup** after training or POCs
- **Cost control** by removing unused resources
- **Multi-tenancy environments** where bulk cleanup is required

---

<h2>⚡ Features</h2>

<ul>
  <li>✅ Delete resources in the correct <b>dependency order</b> (instances → block storage → load balancers → DBs → networking)</li>
  <li>✅ Works across <b>20+ OCI tenancies</b> using multiple profiles in <code>~/.oci/config</code></li>
  <li>✅ Uses <b>OCI Python SDK</b> with built-in waiters for safe deletion</li>
  <li>✅ Supports <b>compartment-level cleanup</b> (target specific compartments instead of wiping entire tenancy)</li>
  <li>✅ Modular design → extend to add dry-run mode, exclusions, or tagging filters</li>
</ul>

---

<h2>🛠️ How It Works</h2>

<ol>
  <li><b>Authentication:</b> The script reads profiles from <code>~/.oci/config</code> (one per tenancy)</li>
  <li><b>Compartment Targeting:</b> You specify the compartments to clean in a Python dictionary</li>
  <li><b>Ordered Deletion:</b> 
    <ul>
      <li>Compute Instances → terminated</li>
      <li>Block Volumes → deleted</li>
      <li>Load Balancers → deleted</li>
      <li>Databases → terminated</li>
      <li>VCNs and sub-resources (subnets, gateways, route tables, security lists) → deleted</li>
    </ul>
  </li>
  <li><b>Loop:</b> Script iterates over all profiles and runs cleanup for each compartment</li>
</ol>

---

<h2>🚀 Getting Started</h2>

<h3>1. Clone the repository</h3>

```bash
git clone https://github.com/yourusername/oci-cleanup-automation.git
cd oci-cleanup-automation
pip install oci
[TENANCY1]
tenancy=ocid1.tenancy.oc1..aaaa1
user=ocid1.user.oc1..user1
fingerprint=xx:xx:xx:xx
key_file=~/.oci/oci_api_key_t1.pem
region=us-ashburn-1

[TENANCY2]
tenancy=ocid1.tenancy.oc1..aaaa2
user=ocid1.user.oc1..user2
fingerprint=yy:yy:yy:yy
key_file=~/.oci/oci_api_key_t2.pem
region=us-phoenix-1
COMPARTMENTS = {
    "TENANCY1": ["ocid1.compartment.oc1..aaa111"],
    "TENANCY2": ["ocid1.compartment.oc1..aaa222"]
}
python cleanup.py

<h2>Benefits</h2> <ul> <li> <b>Cost Savings:</b> Automatically removes unused resources → no surprise bills</li> <li> <b>Time Efficient:</b> Cleanup that takes hours manually can be done in minutes</li> <li> <b>Safe Execution:</b> Resources deleted in dependency order → avoids errors</li> <li> <b>Multi-Tenancy Support:</b> Scale cleanup across 20+ tenancies with a single command</li> <li> <b>Customizable:</b> Extend with dry-run mode, tag-based filtering, or exclusions</li> </ul>

<h2>Roadmap</h2>
 Add <b>Dry Run Mode</b> (preview deletions before executing)
 Add <b>Tag Filters</b> (delete only tagged resources, e.g., AutoCleanup=True)
 Add <b>Exclusion List</b> (skip critical resources like bastion hosts)
 Dockerize the script for <b>OCI DevOps pipelines</b>
