import common
from common import yml, xml, json

def collect(root, app):
    values = []

    values = []
    config_path = root / "build" / "config.yml"
    yml(config_path, lambda yml: 
        values.append({"path": config_path, "version": yml['info']['version']}),
    )

    wails_exe_manifest_path = root / "build" / "windows" / "wails.exe.manifest"
    xml(wails_exe_manifest_path, lambda xml: (
        x := xml.find('.//{urn:schemas-microsoft-com:asm.v1}assemblyIdentity'),
        version := x.get('version'),
        values.append({"path": wails_exe_manifest_path, "assembly_version": version}),
    ))

    msix_manifest_path = root / "build" / "windows" / "msix" / "app_manifest.xml"
    xml(msix_manifest_path, lambda xml: (
        ns := {
            'appx': 'http://schemas.microsoft.com/appx/manifest/foundation/windows10'
        },
        x := xml.find('.//appx:Identity', ns),
        values.append({"path": msix_manifest_path, "Package.Version": x.get("Version")})
    ))

    info_json_path = root / "build" / "windows" / "info.json"
    json(info_json_path, lambda json: (
        values.append({"path": info_json_path, "fixed.file_version": json['fixed']['file_version']}),
        values.append({"path": info_json_path, "info.0409.ProductVersion": json['info']['0409']['ProductVersion']})
    ))

    msix_template_path = root / "build" / "windows" / "msix" / "template.xml"
    xml(msix_template_path, lambda xml: (
        ns := {
            'msix': "http://schemas.microsoft.com/msix/packaging/msixpackagingtool/template/2022"
        },
        x := xml.find('msix:PackageInformation', ns),
        values.append({"path": msix_template_path, "PackageInformation.Version": x.get("Version")})
    ))

    return values