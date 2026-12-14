; Instalador de VOCES STUDIO para Windows (Inno Setup 6)
; Se compila en GitHub Actions: iscc /DAppVersion=2.0.0 installer\voces_studio.iss

#ifndef AppVersion
  #define AppVersion "2.0.0"
#endif

[Setup]
AppId={{6F1C2A57-3B8E-4D4F-9C1A-7E5B2D9A4C31}
AppName=VOCES STUDIO
AppVersion={#AppVersion}
AppVerName=VOCES STUDIO {#AppVersion}
AppPublisher=Jordan Araya Aguilera
AppPublisherURL=https://github.com/Jordan-Data21/Convertidor-Voz
AppSupportURL=https://github.com/Jordan-Data21/Convertidor-Voz/issues
AppUpdatesURL=https://github.com/Jordan-Data21/Convertidor-Voz/releases
VersionInfoVersion={#AppVersion}
VersionInfoCompany=Jordan Araya Aguilera
VersionInfoDescription=Instalador de VOCES STUDIO
VersionInfoProductName=VOCES STUDIO
; Se instala solo para el usuario actual: no pide permisos de administrador
PrivilegesRequired=lowest
DefaultDirName={localappdata}\Programs\VOCES STUDIO
DefaultGroupName=VOCES STUDIO
DisableProgramGroupPage=yes
DisableDirPage=yes
OutputDir=..\dist
OutputBaseFilename=VOCES_STUDIO-Instalador-Windows
SetupIconFile=icon.ico
UninstallDisplayIcon={app}\voces-studio.exe
UninstallDisplayName=VOCES STUDIO
Compression=lzma2/max
SolidCompression=yes
WizardStyle=modern
ShowLanguageDialog=auto
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
CloseApplications=yes

[Languages]
Name: "es"; MessagesFile: "compiler:Languages\Spanish.isl"
Name: "en"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"

[Files]
Source: "..\build\windows\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs
Source: "..\LICENSE"; DestDir: "{app}"; DestName: "LICENSE.txt"; Flags: ignoreversion
Source: "..\src\assets\LICENCIAS_TERCEROS.txt"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{autoprograms}\VOCES STUDIO"; Filename: "{app}\voces-studio.exe"
Name: "{autodesktop}\VOCES STUDIO"; Filename: "{app}\voces-studio.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\voces-studio.exe"; Description: "{cm:LaunchProgram,VOCES STUDIO}"; Flags: nowait postinstall skipifsilent
