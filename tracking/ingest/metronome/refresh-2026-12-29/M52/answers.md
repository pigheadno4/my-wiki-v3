# M52 · answer and route audit

These checks use the reviewed chapter and its dated evidence. They measure answer support and route integrity. A blind search benchmark would need a separate run.

## M0228 · Athena

Route through `wiki/index.md` → `wiki/metronome-index.md` → `wiki/concepts/metronome/metronome-reporting-and-analytics.md` → `wiki/sources/metronome/source-metronome-guides-reporting-insights-data-export-destinations-athena.md` → `raw/metronome/guides/reporting-insights/data-export/destinations/athena-2026-12-29.md`.

**What does the Metronome Athena guide configure, and who must do what before it can be used?**

The December 29, 2026 guide configures Athena as a Metronome data export destination. You create an S3 staging bucket, record its name and region, and configure IAM permissions for Athena, Glue and S3. For the default, preferred role-based setup, you need a trust policy populated with the data-syncing service’s identifier. Create the role with that trust policy, attach the access policy and record the role ARN. An IAM user with HMAC keys is an alternative (lines 19–41, 43–120 and 131–148).

PASS · Q1 covers Athena as a Metronome data export destination. The person configuring AWS creates an S3 staging bucket, records its name and region, and grants the data-syncing service Athena, Glue and S3 permissions. The default, preferred role setup requires a trust policy populated with the service’s identifier. The person configuring AWS attaches the access policy to the role and records its ARN. An IAM user with HMAC keys is an alternative. Lines 19–41, 43–120 and 131–148 support these steps.

**Which setup choices, restrictions or required handoff details matter for Athena? Separate setup from a confirmed outcome.**

For Metronome’s Athena destination, use workgroup `primary` unless connection configuration specifies another. A missing schema is created automatically before transfer. Onboarding uses `schema` for the final data folder in S3 and `database` for the Athena query results folder (lines 57–60 and 122–127). For role-based access, securely share the database, schema, workgroup, bucket name, bucket region and IAM role ARN with Metronome. The alternative IAM user instructions stop at recording the HMAC access key ID and secret access key. The December 29, 2026 guide ends with the role-based handoff and provides no confirmation of a successful connection or data transfer (lines 131–152).

PASS · Q2 covers Athena connection settings and handoff. Use the primary workgroup unless connection configuration specifies another. The guide says a missing schema is created automatically before transfer. The schema names the S3 folder for final data and the database names the folder for Athena query results. For role-based access, securely share the database, schema, workgroup, bucket name, bucket region and IAM role ARN with Metronome. The IAM user instructions end with recording the HMAC access key ID and secret access key. The capture documents setup and handoff without confirming a connection or transfer. Lines 57–60, 122–127 and 131–152 support this reading.

## M0229 · Big Query

Route through `wiki/index.md` → `wiki/metronome-index.md` → `wiki/concepts/metronome/metronome-reporting-and-analytics.md` → `wiki/sources/metronome/source-metronome-guides-reporting-insights-data-export-destinations-bigquery.md` → `raw/metronome/guides/reporting-insights/data-export/destinations/bigquery-2026-12-29.md`.

**What does the Metronome Big Query guide configure, and who must do what before it can be used?**

The guide configures Metronome data export to BigQuery through a Cloud Storage staging bucket. For default role-based access, the person configuring Google Cloud needs the syncing service’s account name, creates a separate project service account, grants it BigQuery and bucket access, and grants the syncing account Service Account User and Service Account Token Creator on the new account. They record the new account’s email for the connection handoff (lines 19–39, 50–72, 84–104, 115–117).

PASS · Q1. The guide configures a BigQuery export destination with a Cloud Storage staging bucket. For default role-based access, the person configuring Google Cloud obtains the syncing service’s account name, creates a separate project service account, grants it BigQuery and bucket access, and grants the syncing account Service Account User and Service Account Token Creator on the new account. They record the new account’s distinct email and securely share the connection details with Metronome. Lines 19–39, 50–72, 84–104 and 108–117 support these steps.

**Which setup choices, restrictions or required handoff details matter for Big Query? Separate setup from a confirmed outcome.**

Role-based access is preferred. A JSON key for direct sign-in is an alternative (lines 75–82). For a new dataset, the minimum project permissions are `bigquery.datasets.create`, `bigquery.datasets.get` and `bigquery.jobs.create`. For an existing dataset, grant the project service account BigQuery Data Owner or the listed minimum dataset permissions, including table deletion. Only `bigquery.jobs.create` remains required at project level (lines 39–68). Grant that account Storage Admin on the staging bucket. Its BigQuery-supported location must match an existing dataset and determines the region for a new one (lines 90–104). Securely share the Project ID, Bucket Name, Bucket Location, Destination Schema Name and Service Account name with Metronome. The guide ends at this handoff without confirming a successful connection or data delivery (lines 71, 108–117).

PASS · Q2. The guide prefers role-based access and offers a JSON key for direct sign-in. For a new dataset, the minimum project permissions are `bigquery.datasets.create`, `bigquery.datasets.get` and `bigquery.jobs.create`. For an existing dataset, the project service account needs BigQuery Data Owner or the listed dataset permissions, including table deletion, plus `bigquery.jobs.create` at project level. Grant that account Storage Admin on the staging bucket. Choose a BigQuery-supported location that matches an existing destination dataset or determines the location of a new one. Securely share the Project ID, Bucket Name, Bucket Location, Destination Schema Name and Service Account name with Metronome. The capture ends at handoff and confirms neither connection nor delivery. Lines 39–68, 71, 75–82, 90–104 and 108–117 support this reading.

## M0230 · ClickHouse

Route through `wiki/index.md` → `wiki/metronome-index.md` → `wiki/concepts/metronome/metronome-reporting-and-analytics.md` → `wiki/sources/metronome/source-metronome-guides-reporting-insights-data-export-destinations-clickhouse.md` → `raw/metronome/guides/reporting-insights/data-export/destinations/clickhouse-2026-12-29.md`.

**What does the Metronome ClickHouse guide configure, and who must do what before it can be used?**

The December 29, 2026 guide configures ClickHouse as the final destination for Metronome exports. You must make the instance reachable over the public internet, create a database writer with the listed privileges and configure staging. SSH tunneling is unsupported. If your network requires allowlisting, use the service's regional static IP for cloud-hosted deployments or request the egress IP from Metronome support for private-cloud or self-hosted deployments. The service uses staging storage and temporary tables before merging data into ClickHouse (lines 19–43, 56–78).

PASS · Q1 covers ClickHouse as the destination for Metronome data exports. You must provide public internet access, create a writer with the specified grants and configure staging. SSH tunneling is unsupported. If allowlisting is required, use the regional cloud IP or obtain the private-cloud or self-hosted egress IP from Metronome support. The data-syncing service stages files, loads temporary tables and merges data into the target tables. Lines 19–78 support these roles and prerequisites.

**Which setup choices, restrictions or required handoff details matter for ClickHouse? Separate setup from a confirmed outcome.**

To add the ClickHouse destination, use native TCP rather than HTTPS and supply the host, port, cluster, database, schema, writer username and password, and staging details. The password allows only ASCII letters, digits, dashes and underscores. Choose S3 or GCS, or use implicit staging if the cluster has staging resources enabled with environment credentials. Depending on the integration version, `database` and `schema` appear as `connection_database` and `write_database`. The connection and write targets may differ. These steps describe configuration. The December 29, 2026 capture provides no confirmation of a successful connection or export (lines 52–54, 68–78, 84–112).

PASS · Q2 covers the ClickHouse destination connection. Use native TCP and supply the host, port, cluster, database, schema, writer credentials and staging details. Passwords allow only ASCII letters, digits, dashes and underscores. Choose S3, GCS or implicit staging when the cluster has staging resources enabled with environment credentials. Field names vary by integration version, and the connection and write databases may differ. Lines 52–54, 68–78 and 84–108 support these requirements. Lines 110–123 explain how to query resulting tables with FINAL. The capture records no successful connection or export.

## M0231 · Databricks

Route through `wiki/index.md` → `wiki/metronome-index.md` → `wiki/concepts/metronome/metronome-reporting-and-analytics.md` → `wiki/sources/metronome/source-metronome-guides-reporting-insights-data-export-destinations-databricks.md` → `raw/metronome/guides/reporting-insights/data-export/destinations/databricks-2026-12-29.md`.

**What does the Metronome Databricks guide configure, and who must do what before it can be used?**

The December 29, 2026 guide configures a Databricks SQL warehouse to receive Metronome exports. For the default integration, you need Unity Catalog enabled on the workspace. Create a warehouse for writing with Unity Catalog on and the `Preview` channel selected (lines 19–33). Create a token for the data transfer service, grant the token’s principal access to the target catalog and schema, then securely share the connection details and token (lines 37–69 and 81–96).

PASS · Q1 covers the Databricks SQL warehouse that receives Metronome exports. The person setting up the destination must enable Unity Catalog on the workspace for the default integration, create a writing warehouse with Unity Catalog on and the Preview channel selected, create a token for the transfer service, grant the token’s principal catalog and schema access, and securely share the connection details and token. Lines 19–33, 37–69 and 81–96 support these steps.

**Which setup choices, restrictions or required handoff details matter for Databricks? Separate setup from a confirmed outcome.**

The December 29, 2026 guide uses a personal access token or a service principal token generated with your personal token. For the latter, give the service principal Databricks SQL Access, Workspace Access and `Can use` permission for both personal access tokens and the warehouse (lines 49–69). Grant the chosen principal `USE CATALOG` and either `ALL PRIVILEGES` or all nine listed schema privileges (lines 81–92). Record the port, but the secure handoff calls for the server hostname, HTTP path, catalog, schema name and access token (lines 45 and 96). The handoff is the last setup step. The guide gives no check for a successful connection or delivered data (lines 94–96).

PASS · Q2 covers authentication, permissions and the Databricks destination handoff. A personal access token can serve directly or generate a service principal token. The service principal needs Databricks SQL Access, Workspace Access and Can use permission for both personal access tokens and the warehouse. The connection principal needs USE CATALOG on the target catalog and either ALL PRIVILEGES or all nine listed privileges on the target schema. Record the port with the connection details. The secure handoff lists the server hostname, HTTP path, catalog, schema name and access token. The guide ends there without a connection or delivery check. Lines 45, 49–69, 81–92 and 94–96 support these distinctions.

## M0232 · GCS

Route through `wiki/index.md` → `wiki/metronome-index.md` → `wiki/concepts/metronome/metronome-reporting-and-analytics.md` → `wiki/sources/metronome/source-metronome-guides-reporting-insights-data-export-destinations-gcs.md` → `raw/metronome/guides/reporting-insights/data-export/destinations/gcs-2026-12-29.md`.

**What does the Metronome GCS guide configure, and who must do what before it can be used?**

The Metronome GCS guide configures a Google Cloud Storage bucket to receive data exports. For the default role-based setup, obtain the data-syncing service’s account name, create a separate transfer service account in GCP and grant the service’s account access to it as a service account user and token creator (lines 19–29). Create the bucket, grant the new transfer account Storage Legacy Bucket Writer and securely share the bucket name, folder name and transfer account email with Metronome to complete the connection (lines 47–63).

PASS · Q1 covers a Google Cloud Storage bucket configured to receive Metronome data exports. For default role-based access, you obtain the data-syncing service’s account name, create a separate transfer service account in GCP and grant the existing account user and token creator access on the new account. You create the bucket, grant the transfer account Storage Legacy Bucket Writer and securely provide Metronome with the bucket name, folder name and transfer account email. Lines 19–29, 47–57 and 61–63 support these steps.

**Which setup choices, restrictions or required handoff details matter for GCS? Separate setup from a confirmed outcome.**

Metronome prefers role-based access and also documents HMAC authentication. For HMAC, the guide directs you to create a key for the new transfer account and record the access key and secret (lines 21–45). Choose a bucket name and region, then grant Storage Legacy Bucket Writer to the new transfer account. Public access prevention is recommended (lines 47–57). The secure handoff to Metronome lists the bucket name, chosen folder name and new transfer account email. The guide ends at that handoff and provides no confirmation of a successful connection or data delivery (lines 28, 61–63).

PASS · Q2 covers authentication, bucket permissions and the connection handoff. The guide prefers role-based access and shows how to create an HMAC key for the transfer account and record its access key and secret. You choose a bucket name and region and grant the transfer account Storage Legacy Bucket Writer. The guide recommends public access prevention. The secure handoff lists the bucket name, chosen folder name and new transfer account email. The capture ends at that step without confirming a connection or data delivery. Lines 21–45, 47–57 and 61–63 support these distinctions.

## M0233 · MySQL Aurora

Route through `wiki/index.md` → `wiki/metronome-index.md` → `wiki/concepts/metronome/metronome-reporting-and-analytics.md` → `wiki/sources/metronome/source-metronome-guides-reporting-insights-data-export-destinations-mysql-aurora.md` → `raw/metronome/guides/reporting-insights/data-export/destinations/mysql-aurora-2026-12-29.md`.

**What does the Metronome MySQL Aurora guide configure, and who must do what before it can be used?**

The December 29, 2026 guide configures Aurora MySQL to receive Metronome exports. If the database is behind security groups or a firewall, you need the syncing service’s static IP before starting. Record the RDS endpoint and port, confirm public accessibility, allowlist the service IPs and check the VPC network ACLs. Create a writer account and securely share the connection details to complete setup (lines 19–45, 49–81 and 83–106).

PASS · Q1. The guide configures Aurora MySQL to receive Metronome exports. If security groups or a firewall protect the database, the person configuring it needs the syncing service’s static IP. They record the RDS endpoint and port, confirm public accessibility, allowlist the service IPs, check the VPC network ACLs, create and authorize a writer, and securely share the connection details. Lines 19–45, 49–81 and 83–106 support these steps.

**Which setup choices, restrictions or required handoff details matter for MySQL Aurora? Separate setup from a confirmed outcome.**

Use the Aurora MySQL instance’s actual port. The December 29, 2026 guide mentions `5432` as an example. Add each service IP with `/32` to one writer security group. If the corresponding allow rules are missing, permit inbound traffic from the Prequel static IP to the database port and outbound traffic to ports `1024–65535` at `0.0.0.0/0` (lines 29–45 and 67–81). The sample writer grant includes `DELETE` and `DROP` across all databases despite the narrower scope described in Step 1. The service creates the schema by default. If you create it first, grant the writer `ALL PRIVILEGES` on that database (lines 25 and 83–102). Securely share the host name, database name, port, chosen schema name, username and password. The guide ends with this handoff and provides no confirmation of a successful connection or data delivery (lines 104–106).

PASS · Q2. Use the recorded Aurora MySQL port. The guide gives `5432` as an example. Allowlist each service IP with `/32` in one writer security group. Where ACL rules are missing, allow inbound access from the Prequel static IP to the database port and outbound access to ports `1024–65535` at `0.0.0.0/0` (lines 29–45 and 67–81). Step 1 describes access to part of the database, but the sample grant includes `DELETE` and `DROP` on `*.*`. The service creates a schema by default. If you create it first, grant the writer `ALL PRIVILEGES` on that database (lines 25 and 83–102). Securely share the host name, database name, port, chosen schema name, username and password. The capture ends at that handoff without confirming a connection or data delivery (lines 104–106).

## M0234 · MySQL

Route through `wiki/index.md` → `wiki/metronome-index.md` → `wiki/concepts/metronome/metronome-reporting-and-analytics.md` → `wiki/sources/metronome/source-metronome-guides-reporting-insights-data-export-destinations-mysql-generic.md` → `raw/metronome/guides/reporting-insights/data-export/destinations/mysql-generic-2026-12-29.md`.

**What does the Metronome MySQL guide configure, and who must do what before it can be used?**

The guide configures MySQL as a Metronome data export destination. If security groups or a firewall protect your database, you need the syncing service’s static IP to allow traffic in both directions (lines 19–28). You create a MySQL writer user, grant it access and securely share the connection details. The service creates the schema by default, or you can create it before connecting and grant the writer access to it (lines 30–53).

PASS · Q1 covers MySQL as a Metronome data export destination. If security groups or a firewall protect the database, you need the syncing service’s static IP to allow traffic in both directions (lines 19–28). You create a writer user, grant it privileges and securely share the connection details. The service creates the schema by default. If you create it before connecting, you must grant the writer privileges on it (lines 30–53).

**Which setup choices, restrictions or required handoff details matter for MySQL? Separate setup from a confirmed outcome.**

For a protected MySQL destination, allow incoming traffic from the syncing service’s static IP to your host and port, usually `3306`, and outgoing traffic from ports `1024` through `65535` to that IP (lines 19–28). The documented writer grant covers `*.*` and includes `DELETE` and `DROP`. If you precreate the schema, grant the writer `ALL PRIVILEGES` on that database (lines 30–49). Although MySQL treats schema and database as synonyms, the secure handoff lists both the database name and chosen schema name, along with the host name, port, username and password. The guide ends at connection setup and gives no check for successful data delivery (lines 49–53).

PASS · Q2 covers network access, writer privileges and the secure handoff for MySQL. For a protected database, allow incoming connections from the service’s static IP to the host and port, usually 3306, and outgoing connections from ports 1024 through 65535 to that IP (lines 19–28). The documented grant covers *.* and includes DELETE and DROP. For a schema you create in advance, the guide specifies ALL PRIVILEGES on that database (lines 30–49). MySQL treats schema and database as synonyms, yet the guide asks you to securely share both names along with the host name, port, username and password. The guide ends with connection setup and supplies no check for successful data delivery (lines 49–53).

## M0235 · Postgres AWS

Route through `wiki/index.md` → `wiki/metronome-index.md` → `wiki/concepts/metronome/metronome-reporting-and-analytics.md` → `wiki/sources/metronome/source-metronome-guides-reporting-insights-data-export-destinations-postgres-aws.md` → `raw/metronome/guides/reporting-insights/data-export/destinations/postgres-aws-2026-12-29.md`.

**What does the Metronome Postgres AWS guide configure, and who must do what before it can be used?**

The December 29, 2026 guide configures an Amazon RDS or Aurora PostgreSQL database to receive Metronome exports. If security groups or a firewall protect the database, obtain the data-syncing service’s static IP before configuring access. You configure the network rules, create a writer with `CREATE` and `TEMPORARY` on the database, and securely share the connection details. The service creates the schema by default. If you create it in advance, grant the writer `ALL` on that schema (lines 19–25, 27–45, 49–81, 83–106).

PASS · Q1 covers an Amazon RDS or Aurora PostgreSQL destination for Metronome exports. If security groups or a firewall protect the database, the person configuring it needs the data-syncing service’s static IP before Step 1. They configure network access, create a writer with CREATE and TEMPORARY on the database, and securely share the connection details. The service creates the schema by default. Anyone creating it in advance must grant the writer ALL on that schema. Lines 19–45, 49–81 and 83–106 support these steps.

**Which setup choices, restrictions or required handoff details matter for Postgres AWS? Separate setup from a confirmed outcome.**

The December 29, 2026 guide calls for `Publicly accessible` set to `Yes` and a Custom TCP rule in one attached security group for all service IPs, each with `/32`, on the actual database port, usually `5432` (lines 27–45). For each VPC network ACL direction, skip adding a rule if the corresponding `0.0.0.0/0` allow rule exists. Otherwise allow inbound access from the Prequel static IP on the database port and outbound traffic to `0.0.0.0/0` on ports `1024–65535` (lines 49–81). Grant the writer `CREATE` and `TEMPORARY` on the database and `ALL` on any schema you create in advance (lines 83–102). Securely share the host name, database name, port, chosen schema name, username and password. The guide ends at this handoff and provides no confirmation of a successful connection or data delivery (lines 104–106).

PASS · Q2 covers access restrictions and the connection handoff for the Postgres AWS destination. Set Publicly accessible to Yes and configure one attached security group for Custom TCP on the actual database port, usually 5432, with each service IP expressed as /32. Check each network ACL direction separately. If the corresponding 0.0.0.0/0 allow rule is missing, allow inbound traffic from the Prequel static IP on the database port or outbound traffic to 0.0.0.0/0 on ports 1024–65535, as applicable. Grant the writer CREATE and TEMPORARY on the database and ALL on a schema you create in advance. Securely share the host name, database name, port, chosen schema name, username and password. Lines 27–45, 49–81, 83–102 and 104–106 document the setup and handoff. The capture provides no confirmation of a successful connection or export delivery.

## M0236 · Postgres

Route through `wiki/index.md` → `wiki/metronome-index.md` → `wiki/concepts/metronome/metronome-reporting-and-analytics.md` → `wiki/sources/metronome/source-metronome-guides-reporting-insights-data-export-destinations-postgres-generic.md` → `raw/metronome/guides/reporting-insights/data-export/destinations/postgres-generic-2026-12-29.md`.

**What does the Metronome Postgres guide configure, and who must do what before it can be used?**

The December 29, 2026 guide configures Postgres as a Metronome data export destination. If security groups or a firewall protect the database, you need the syncing service’s static IP to configure access. You create a writer account, grant it database and any applicable schema privileges, then securely share the connection details with Metronome (lines 19–28, 30–49 and 51–53).

PASS · Q1 covers Postgres as a Metronome data export destination. You configure network access using the syncing service’s static IP if security groups or a firewall protect the database, create a writer account, grant the applicable privileges and securely share connection details with Metronome. Lines 19–28, 30–49 and 51–53 support these steps.

**Which setup choices, restrictions or required handoff details matter for Postgres? Separate setup from a confirmed outcome.**

For a protected Postgres destination, allow incoming connections from the service’s static IP to your host and port, usually `5432`, and outgoing connections from ports `1024` through `65535` to that IP (lines 19–28). Grant the writer `CREATE` and `TEMPORARY` on the database. The service creates the schema by default. If you create it in advance, grant the writer `ALL` on that schema (lines 41–49). Securely share the host name, database name, port, chosen schema name, username and password with Metronome. The December 29, 2026 guide ends with this handoff and gives no confirmation of a successful connection or data delivery (lines 51–53).

PASS · Q2 covers access rules, writer privileges, schema creation and the connection handoff. For a protected database, allow incoming connections from the service’s static IP to the host and port, usually `5432`, and outgoing connections from ports `1024` through `65535` to that IP (lines 19–28). Grant the writer `CREATE` and `TEMPORARY` on the database. The service creates the schema by default. If you create it in advance, grant the writer `ALL` on that schema (lines 41–49). Securely share the host name, database name, port, chosen schema name, username and password with Metronome (lines 51–53). The capture ends at this handoff and confirms neither a successful connection nor data delivery.

## M0237 · Redshift

Route through `wiki/index.md` → `wiki/metronome-index.md` → `wiki/concepts/metronome/metronome-reporting-and-analytics.md` → `wiki/sources/metronome/source-metronome-guides-reporting-insights-data-export-destinations-redshift.md` → `raw/metronome/guides/reporting-insights/data-export/destinations/redshift-2026-12-29.md`.

**What does the Metronome Redshift guide configure, and who must do what before it can be used?**

The guide configures Redshift as the destination for Metronome data exports. You create a limited Redshift writer, grant database `CREATE` and `TEMPORARY`, and allow the sync service’s static IP on the cluster port if your network requires it (lines 19–22 and 44–92). You also create an S3 staging bucket and configure AWS access. The default IAM role needs a trust policy populated with the sync service’s identifier and a permissions policy for S3 and Redshift (lines 94–144). You securely share the destination details with Metronome to complete the connection (lines 156–158).

PASS · Q1. Redshift is the Metronome data export destination and S3 provides staging. You create a limited writer, grant database CREATE and TEMPORARY, allow the sync service’s static IP on the cluster port if required, configure AWS access and securely share connection details with Metronome. The default IAM role requires a trust policy populated with the sync service’s identifier and a permissions policy for S3 and Redshift. Lines 19–22, 44–92, 94–144 and 156–158 support these steps.

**Which setup choices, restrictions or required handoff details matter for Redshift? Separate setup from a confirmed outcome.**

With role-based authentication, you can disable the Redshift writer’s password. The service creates the chosen schema on first connection by default. For an existing schema, grant the writer `ALL` on it before dropping database `CREATE` and keep database `TEMPORARY` (lines 53–70). Record the staging bucket name and AWS Region (line 100). For the role-based setup, securely share the host, database, cluster, chosen schema, IAM role ARN and staging bucket details with Metronome (lines 144 and 156–158). The IAM user alternative tells you to record the HMAC access key ID and secret access key but gives no separate handoff instructions (lines 146–154). The guide ends at setup and provides no confirmation of a successful connection or data delivery (lines 156–158).

PASS · Q2. Role-based authentication permits a password-disabled writer. The service creates the chosen schema on first connection by default. For an existing schema, grant the writer ALL on that schema before optionally removing database CREATE and retain database TEMPORARY. Record the staging bucket name and AWS Region. For role-based setup, securely share the host, database, cluster, chosen schema, IAM role ARN and staging bucket details with Metronome. The IAM user alternative directs you to record the HMAC access key ID and secret access key but gives no separate handoff instructions. The capture ends with setup and confirms neither connection nor delivery. Lines 53–70, 100, 144 and 146–158 support this reading.

## M0238 · S3

Route through `wiki/index.md` → `wiki/metronome-index.md` → `wiki/concepts/metronome/metronome-reporting-and-analytics.md` → `wiki/sources/metronome/source-metronome-guides-reporting-insights-data-export-destinations-s3.md` → `raw/metronome/guides/reporting-insights/data-export/destinations/s3-2026-12-29.md`.

**What does the Metronome S3 guide configure, and who must do what before it can be used?**

The guide configures an Amazon S3 bucket to receive Metronome data exports. You create the bucket and configure AWS access. For the default IAM role setup, you need a trust policy populated with the data-syncing service’s identifier. Attach the IAM permissions policy to the role, then securely share the bucket name, region and role ARN with Metronome to complete the connection (lines 19–41, 43–71, 80–87 and 99–101).

PASS · Q1. The object is an Amazon S3 bucket configured to receive Metronome data exports. The person setting up the destination creates the bucket, records its name and AWS Region, and configures AWS access. The default IAM role requires a trust policy populated with the data-syncing service’s identifier and an attached permissions policy. The person configuring the role securely shares the bucket name, region and role ARN with Metronome to complete the connection. Lines 19–41, 43–71, 80–87 and 99–101 support these steps.

**Which setup choices, restrictions or required handoff details matter for S3? Separate setup from a confirmed outcome.**

Metronome prefers IAM role authentication (lines 21 and 89–90). For the alternative AWS user setup, attach the IAM permissions policy created in Step 2 to the user and record the HMAC access key ID and secret access key (lines 54–71 and 95–97). The role-based handoff requires securely sharing the bucket name, region and role ARN with Metronome. The guide gives no separate handoff instructions for HMAC keys (lines 89–101). The IAM policy grants `s3:PutObject` and `s3:DeleteObject` on bucket objects. The default connection test needs delete access for cleanup. You can remove it once the test succeeds and the destination has been added because S3 destinations are append-only by default (lines 54–75). The setup instructions provide no confirmation that an export was delivered (lines 73–75 and 99–101).

PASS · Q2. The guide prefers IAM role authentication. The alternative AWS user setup calls for attaching the same permissions policy and recording the HMAC access key ID and secret access key. The guide specifies a secure handoff of the bucket name, region and role ARN for the role setup and gives no separate HMAC handoff instructions. The policy grants s3:PutObject and s3:DeleteObject on bucket objects. The default connection test needs delete access to clean up test artifacts. That permission can be removed after the test succeeds and the destination has been added because S3 destinations are append-only by default. The guide reports no confirmed export delivery. Lines 21, 54–75 and 89–101 support these distinctions.

## M0239 · S3 Compatible

Route through `wiki/index.md` → `wiki/metronome-index.md` → `wiki/concepts/metronome/metronome-reporting-and-analytics.md` → `wiki/sources/metronome/source-metronome-guides-reporting-insights-data-export-destinations-s3-compatible.md` → `raw/metronome/guides/reporting-insights/data-export/destinations/s3-compatible-2026-12-29.md`.

**What does the Metronome S3 Compatible guide configure, and who must do what before it can be used?**

The guide covers connecting an S3-compatible bucket as a Metronome data export destination. You create an HMAC access ID and secret following your object storage platform’s instructions, then securely share those credentials and the bucket and folder details with Metronome to complete the connection (lines 19–27).

PASS · Q1 covers an S3-compatible object storage bucket used as a Metronome data export destination. The person setting it up follows the storage platform’s instructions to create an HMAC access ID and secret, then securely shares the credentials and destination details with Metronome. Line 19 explains HMAC authentication, lines 21–23 cover credential creation and lines 25–27 identify the handoff.

**Which setup choices, restrictions or required handoff details matter for S3 Compatible? Separate setup from a confirmed outcome.**

For an S3-compatible export destination, choose a folder and securely share the bucket host, bucket name, chosen folder name, HMAC access ID and HMAC secret with Metronome. The guide describes this handoff as the step to complete the connection. It gives no procedure for confirming that an export reached the bucket (lines 21–27).

PASS · Q2 covers the connection details for that bucket. The person setting it up chooses a folder and securely shares the bucket host, bucket name, chosen folder name, HMAC access ID and HMAC secret with Metronome. Line 27 lists all five items and describes the handoff as the step to complete the connection. The guide ends there without a delivery check.

## M0240 · Sheets

Route through `wiki/index.md` → `wiki/metronome-index.md` → `wiki/concepts/metronome/metronome-reporting-and-analytics.md` → `wiki/sources/metronome/source-metronome-guides-reporting-insights-data-export-destinations-sheets.md` → `raw/metronome/guides/reporting-insights/data-export/destinations/sheets-2026-12-29.md`.

**What does the Metronome Sheets guide configure, and who must do what before it can be used?**

The guide configures a Google Sheet as a Metronome data export destination. The person setting it up must create a new sheet and share it with the service account identified by the destination onboarding form. Grant that account **Editor** access and click **Send**, then test the connection and save the destination (lines 19–26).

PASS · Q1. The guide configures a Google Sheet as a Metronome data export destination. The person setting it up creates a new sheet, shares it with the service account using the email generated by the destination onboarding form, grants that account Editor access and clicks Send. The person then tests the connection and saves the destination. Lines 19–22 establish creation and sharing. Lines 24–26 establish the connection steps.

**Which setup choices, restrictions or required handoff details matter for Sheets? Separate setup from a confirmed outcome.**

You can choose the folder for the new Google Sheet. Use the service account email generated in the destination onboarding form, grant **Editor** access and click **Send** (lines 19–22). Testing the connection and saving the destination complete connection setup. The guide describes how the initial sync loads each table into a separate tab and how refreshes follow the designated frequency. It gives no specific interval or confirmation that a sync succeeded (lines 24–26).

PASS · Q2. The person setting up the Sheets destination can choose the folder for the new sheet. Sharing requires the generated service account email, Editor access and Send (lines 19–22). Testing and saving complete connection setup. Line 26 describes a separate tab for each data table during the initial sync and refreshes at the designated frequency. It specifies no interval and provides no evidence that a sync succeeded.

## M0241 · Snowflake

Route through `wiki/index.md` → `wiki/metronome-index.md` → `wiki/concepts/metronome/metronome-reporting-and-analytics.md` → `wiki/sources/metronome/source-metronome-guides-reporting-insights-data-export-destinations-snowflake.md` → `raw/metronome/guides/reporting-insights/data-export/destinations/snowflake-2026-12-29.md`.

**What does the Metronome Snowflake guide configure, and who must do what before it can be used?**

The December 29, 2026 guide configures a Snowflake destination for Metronome data exports. You or a Snowflake admin on your team must have both `SECURITYADMIN` and `SYSADMIN`. Review and run the setup script to configure the transfer role and user, create or select a warehouse and database, and grant access. For the recommended service user, locate the generated public key and set the complete `RSA_PUBLIC_KEY`. If network policies apply, allowlist the syncing service’s IP `35.192.85.117` (lines 19–29, 31–86, 124–146).

PASS · Q1 covers Snowflake as a Metronome data export destination. You or a Snowflake admin on your team must have both SECURITYADMIN and SYSADMIN to review and run the setup script, configure the transfer role and user, create or select the warehouse and database, and grant access. The recommended service-user setup requires the complete generated public key. Where network policies apply, allowlist 35.192.85.117. Lines 19–29, 31–86 and 124–146 support the answer.

**Which setup choices, restrictions or required handoff details matter for Snowflake? Separate setup from a confirmed outcome.**

Step 3 lists the Snowflake host name, database name, chosen schema name, username and password. The December 29, 2026 guide also says Snowflake would disallow service-user passwords by October 2026. Its recommended key-pair setup uses the registered public key and corresponding private key without sharing or storing a password (lines 27–29, 89–105, 155–157, 180–182). The transfer role needs `USAGE` on the warehouse and database, plus `CREATE SCHEMA` on the database or `ALL PRIVILEGES` on a pre-created schema. It must retain ownership of tables and internal stages it creates. One role supports up to two destinations with distinct public keys (lines 159–176, 196–198). A first network policy blocks IPs outside its allowed list (lines 149–153). `Statement executed successfully` confirms script execution. The guide describes default schema creation on initial connection and gives no confirmation of export delivery (lines 109–111, 130, 155–170).

PASS · Q2 covers Snowflake connection details, access restrictions and evidence of completion. Step 3 lists the host, database, chosen schema, username and password. The guide also says Snowflake would disallow service-user passwords by October 2026 and recommends key-pair authentication without password exchange or storage. The answer preserves the schema-dependent grants, ownership requirement, two-destination limit per role, distinct keys and first-policy IP blocking. The success message confirms script execution. The guide describes default schema creation on initial connection and gives no confirmation of export delivery. Lines 27–29, 89–111, 130, 149–176, 180–190 and 196–198 support the answer.

## M0242 · Staging ABS

Route through `wiki/index.md` → `wiki/metronome-index.md` → `wiki/concepts/metronome/metronome-reporting-and-analytics.md` → `wiki/sources/metronome/source-metronome-guides-reporting-insights-data-export-destinations-staging-abs.md` → `raw/metronome/guides/reporting-insights/data-export/destinations/staging-abs-2026-12-29.md`.

**What does the Metronome Staging ABS guide configure, and who must do what before it can be used?**

The Metronome Staging ABS guide covers Azure Blob Storage staging for sources or destinations that require a staging bucket because they lack built-in staging resources. In the Azure portal, you create and configure a storage account, create a container, generate a shared access signature and record the SAS token. You use the staging bucket when connecting your chosen data destination (lines 17–19, 21–34, 36–43 and 47–49).

PASS · Q1 covers the Azure Blob Storage staging bucket that some sources or destinations without built-in staging resources require. The person setting up the destination uses the Azure portal to create and configure a storage account, create a container, generate a shared access signature and record the SAS token. They use the bucket when connecting the destination. Lines 17–19, 21–34, 36–43 and 47–49 support the answer.

**Which setup choices, restrictions or required handoff details matter for Staging ABS? Separate setup from a confirmed outcome.**

For Staging ABS, enable storage account key access and hierarchical namespace and disable soft delete for blobs, containers and file shares. You may deselect “Allow enabling public access on containers” in the storage account’s Advanced settings. Separately, the guide suggests enabling public access from all networks so the destination can reach the storage account (lines 25–30). Create a container and select Blob and File services, Container and Object resource types, and Read, Write, Delete, List, Add, Create and Permanently Delete permissions. Choose the validity window based on your security needs, generate the SAS and record the token (lines 38–43). The guide ends with using the bucket during destination connection. It names no token recipient and provides no confirmation of a successful connection or export (lines 43–49).

PASS · Q2 covers storage account settings, SAS access and the handoff to destination setup. Enable account key access and hierarchical namespace. Disable soft delete for blobs, containers and file shares. The guide allows disabling the container public access option and separately suggests allowing network access from all networks. Select Blob and File services, Container and Object resource types, and Read, Write, Delete, List, Add, Create and Permanently Delete permissions. Choose start and expiry times based on security needs, generate the SAS and record the token. The guide directs the reader to use the bucket during destination connection. It names no token recipient and confirms neither a successful connection nor an export. Lines 25–30, 38–43 and 47–49 support the answer.

## M0243 · Staging GCS

Route through `wiki/index.md` → `wiki/metronome-index.md` → `wiki/concepts/metronome/metronome-reporting-and-analytics.md` → `wiki/sources/metronome/source-metronome-guides-reporting-insights-data-export-destinations-staging-gcs.md` → `raw/metronome/guides/reporting-insights/data-export/destinations/staging-gcs-2026-12-29.md`.

**What does the Metronome Staging GCS guide configure, and who must do what before it can be used?**

Some Metronome export sources or destinations without built-in staging resources require a Google Cloud Storage bucket for transfers. In the GCP console, you create a service account and a staging bucket, grant that account `Storage Object Creator` and `Storage Object Viewer` on the bucket, then generate an HMAC key for the account. Use the bucket when connecting the source or destination (lines 19–35, 39–50, 54).

PASS · Q1 covers the Google Cloud Storage staging bucket required by some sources or destinations without built-in staging. The person configuring the connection creates a GCP service account and bucket, grants that account Storage Object Creator and Storage Object Viewer on the bucket, generates an HMAC key for the same account, and uses the bucket when connecting the source or destination. Lines 19–35, 39–50 and 54 support these steps.

**Which setup choices, restrictions or required handoff details matter for Staging GCS? Separate setup from a confirmed outcome.**

Choose a staging bucket name and region. If prompted, you may enforce public access prevention. You can skip roles during service account creation, then grant `Storage Object Creator` and `Storage Object Viewer` on the bucket (lines 26–35). Record the service account’s HMAC access key and secret. Depending on the connection method, they map to `Bucket Access ID` and `Bucket Secret Key`, respectively (lines 43–50, 54–59). Completing setup prepares the bucket for connection. It does not confirm delivery to the final destination (lines 52–59).

PASS · Q2 covers bucket settings, access and credential handoff. Choose a bucket name and region. Public access prevention is optional if prompted. You can skip roles during service account creation and then grant both roles on the bucket. Record the HMAC access key and secret. Depending on the connection method, these map to Bucket Access ID and Bucket Secret Key, respectively. Lines 26–35, 43–50 and 54–59 support these details. Lines 52–59 direct the reader to use the configured bucket during connection. They provide no confirmation of delivery to the final destination.

## M0244 · Staging S3

Route through `wiki/index.md` → `wiki/metronome-index.md` → `wiki/concepts/metronome/metronome-reporting-and-analytics.md` → `wiki/sources/metronome/source-metronome-guides-reporting-insights-data-export-destinations-staging-s3.md` → `raw/metronome/guides/reporting-insights/data-export/destinations/staging-s3-2026-12-29.md`.

**What does the Metronome Staging S3 guide configure, and who must do what before it can be used?**

The Metronome Staging S3 guide configures intermediate storage for data loads. Some destinations without built-in staging resources require it. For the default role-based access, the person setting up AWS needs a trust policy prepopulated with the data-syncing service’s identifier. They create the bucket and permissions policy, then create an IAM role with that trust policy and attach the permissions policy. They use the bucket when connecting the chosen source or destination (lines 19–23, 45–56, 78–89).

PASS · Q1 covers the S3 staging bucket used for data loads by some destinations without built-in staging. For default role-based access, the AWS operator needs a trust policy populated with the data-syncing service’s identifier, creates the bucket and permissions policy, then creates the IAM role with that trust policy and attaches the permissions policy. The operator uses the bucket when connecting the chosen source or destination. Lines 19–23, 45–56 and 78–89 support this answer.

**Which setup choices, restrictions or required handoff details matter for Staging S3? Separate setup from a confirmed outcome.**

For Metronome Staging S3, record the bucket name, AWS Region and ARN of the successfully created IAM role. Disabling ACLs and blocking all public access are optional AWS recommendations (lines 45–50, 85). Replace `BUCKET_NAME` in the permissions policy. Grant `s3:ListBucket` on the bucket itself and `s3:PutObject`, `s3:GetObject` and `s3:DeleteObject` on `BUCKET_NAME/*`, allowing deletion of staged objects (lines 54–71). The guide ends with using the bucket during connection setup. Role creation alone confirms neither a successful connection nor data delivery (lines 82–89).

PASS · Q2 covers bucket settings, IAM permissions and connection details. Disabling ACLs and blocking all public access are optional AWS recommendations. The operator records the bucket name, AWS Region and created role’s ARN, replaces `BUCKET_NAME` in the policy and grants `s3:ListBucket` on the bucket and `s3:PutObject`, `s3:GetObject` and `s3:DeleteObject` on `BUCKET_NAME/*`. Role creation alone establishes neither a successful connection nor data delivery. Lines 45–50, 54–71 and 82–89 support this answer.

## M0246 · Rated events for finalized invoices

Route through `wiki/index.md` → `wiki/metronome-index.md` → `wiki/concepts/metronome/metronome-reporting-and-analytics.md` → `wiki/sources/metronome/source-metronome-guides-reporting-insights-data-export-rated-events.md` → `raw/metronome/guides/reporting-insights/data-export/rated-events-2026-12-29.md`.

**What does the rated events export cover, and when can a row appear?**

Metronome’s `rated_events` export covers successfully priced usage for closed billing periods. Each row associates a priced portion of usage with the customer, contract, invoice, product and any applicable commit or credit. Product or contract matches and commit or credit splits can produce several rows from one event (lines 27–36, 104–105). Metronome delivers immutable rows once, in the daily snapshot covering invoices finalized since the previous run. The December 29, 2026 guide describes draft rated events as planned. Both rated and unrated tables require enablement through Metronome sales (lines 21, 78–84). SQL billable metrics are excluded. For a metric created mid-period, only usage received after creation is rated, and the finalized invoice reflects that partial coverage (lines 125–126).

PASS · Q1 covers `rated_events` for finalized invoices. One usage event can produce several priced rows through product or contract matches and commit or credit splits. Each row is delivered once after finalization in the daily snapshot covering invoices finalized since the previous run. The guide describes draft rated events as planned and requires sales enablement for both exports. SQL metrics are excluded, and metrics created mid-period cover only usage received after creation. See lines 21, 27–36, 76–84, 104–105 and 125–126.

**What should an analyst check before reconciling usage with an invoice, including any missing or repeated data?**

Use finalized `invoice` and `line_item` data for billed amounts. Join `rated_events` to `invoice` on `invoice_id` and check status because later voids leave rated rows intact. Preserve distinct `rated_event_id` values sharing a `transaction_id` when tracing usage back to `events` (lines 51–55, 104–105, 118–120, 127). Commit and credit allocations can differ because the two models apply commits differently. Commit rates or commit-specific overrides can also change billed totals. Backdated usage received within about 10 seconds of finalization may appear in both exports and exceed invoice usage (lines 128–129, 341).

Compare raw `events` with the latest `unrated_events` snapshot by `snapshot_timestamp`. Earlier snapshots persist. The snapshot runs daily by default and covers a configurable lookback of 34 days by default, based on `received_at`. An event can age out without being billed. Configuration changes can put the same transaction in both exports across runs (lines 133–137, 167–169, 201–216). Neither export covers SQL metrics, otherwise rateable draft usage, never-rated usage outside the window or known-customer events matching only zero-valued `SUM` metrics (lines 171–182). Check metric creation against receipt time because a metric added mid-period leaves earlier usage out of that metric’s rated rows and the invoice can reflect only partial coverage (line 126).

Inspect `unrated_reason` and its subtype. A successful match can hide other failed matches (lines 282–288, 307). Track reflows by environment, `transaction_id` and outcome. Successfully reflowed events can remain in unrated snapshots, and reflows for metrics created after receipt are absent from both exports. Exclude successful reflows from unresolved counts and verify billing against finalized invoices. Contact support for historical corrections. Resending an accepted transaction ID cannot update the event (lines 126, 322–335).

PASS · Q2 covers reconciliation of `events`, `rated_events` and `unrated_events` against finalized invoices. Check invoice status and billed amounts by `invoice_id`, preserve distinct `rated_event_id` values sharing a `transaction_id`, and account for later voids, commit allocation and pricing differences, and backdated arrivals within about 10 seconds of finalization. Use the latest unrated snapshot and check the receipt-based lookback, draft usage, SQL metrics, metric creation time and zero-value sums. Configuration changes, late arrivals and reflows can cause overlap. Track successful reflows by environment and transaction ID, exclude them from unresolved counts and verify billing on finalized invoices. See lines 51–55, 104–105, 118–129, 133–182, 199–216, 282–288 and 329–342.
