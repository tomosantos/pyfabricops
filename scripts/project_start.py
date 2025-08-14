from bootstrap import (
    branch,
    config_path,
    pf,
    project_path, 
    root_path,
    workspace_alias,
    workspace_name,   
    workspace_path,   
    workspace_suffix,
)

capacity_id = '47e63329-0cd6-4096-a3b2-ef649b9c5d67'

workspace = pf.create_workspace(
    workspace_name,
    capacity=capacity_id,
    description='A Microsoft Fabric project with PyFabricOps - Live',
    roles=pf.read_json('../workspaces_roles.json'),
    df=True
)

print(workspace)

# Export the workspace to config
pf.export_workspace_config(
    workspace_name,
    project_path=project_path,
    config_path=config_path,
    branch=branch,
    workspace_suffix=workspace_suffix,
)