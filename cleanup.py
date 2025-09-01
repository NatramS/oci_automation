import oci
from oci.core import VirtualNetworkClient, ComputeClient, BlockstorageClient, LoadBalancerClient, DatabaseClient

# List of tenancy profiles defined in ~/.oci/config
TENANCY_PROFILES = ["TENANCY1", "TENANCY2", "TENANCY3"]  # add up to 20

# Compartments to clean up in each tenancy
# If you want to wipe ENTIRE tenancy, you must list all compartments.
COMPARTMENTS = {
    "TENANCY1": ["ocid1.compartment.oc1..aaa111"],
    "TENANCY2": ["ocid1.compartment.oc1..aaa222", "ocid1.compartment.oc1..aaa223"],
    "TENANCY3": ["ocid1.compartment.oc1..aaa333"]
}

def cleanup_tenancy(profile, compartment_id):
    config = oci.config.from_file("~/.oci/config", profile)

    compute_client = ComputeClient(config)
    block_client = BlockstorageClient(config)
    vcn_client = VirtualNetworkClient(config)
    lb_client = LoadBalancerClient(config)
    db_client = DatabaseClient(config)

    print(f"\n🚀 Starting cleanup for Profile: {profile}, Compartment: {compartment_id}")

    # ---- DELETE INSTANCES ----
    instances = compute_client.list_instances(compartment_id).data
    for inst in instances:
        if inst.lifecycle_state != "TERMINATED":
            print(f"  Terminating instance: {inst.display_name}")
            compute_client.terminate_instance(inst.id)
            oci.wait_until(compute_client, compute_client.get_instance(inst.id),
                           'lifecycle_state', 'TERMINATED')

    # ---- DELETE VOLUMES ----
    volumes = block_client.list_volumes(compartment_id).data
    for vol in volumes:
        print(f"  Deleting volume: {vol.display_name}")
        block_client.delete_volume(vol.id)

    # ---- DELETE LOAD BALANCERS ----
    lbs = lb_client.list_load_balancers(compartment_id).data
    for lb in lbs:
        print(f"  Deleting load balancer: {lb.display_name}")
        lb_client.delete_load_balancer(lb.id)

    # ---- DELETE DATABASES ----
    dbs = db_client.list_db_systems(compartment_id).data
    for db in dbs:
        print(f"  Terminating DB System: {db.display_name}")
        db_client.terminate_db_system(db.id)

    # ---- DELETE NETWORKS ----
    vcns = vcn_client.list_vcns(compartment_id).data
    for vcn in vcns:
        vcn_id = vcn.id
        print(f"  Deleting VCN: {vcn.display_name}")
        # Must remove subnets, gateways, route tables first
        subnets = vcn_client.list_subnets(compartment_id, vcn_id).data
        for subnet in subnets:
            vcn_client.delete_subnet(subnet.id)
        igws = vcn_client.list_internet_gateways(compartment_id, vcn_id).data
        for igw in igws:
            vcn_client.delete_internet_gateway(igw.id)
        vcn_client.delete_vcn(vcn.id)

    print(f"Cleanup complete for {profile} / {compartment_id}")

if __name__ == "__main__":
    for profile in TENANCY_PROFILES:
        for comp in COMPARTMENTS.get(profile, []):
            cleanup_tenancy(profile, comp)
