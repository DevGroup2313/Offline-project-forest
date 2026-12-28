; THE OFFLINE PROJECT  |  Copyright (c) 2026 Yannie D. Forest. All rights reserved.
; NO LICENCE IS GRANTED. See LICENCE.txt.
;
; The Windows installer, made from this repository's own Lucerna kit: built by Inno Setup on GitHub's Windows machine
; from the folder build (dist\TheOfflineProject). It installs for the current user only, with no administrator
; password, into
;   %LOCALAPPDATA%\Programs\The Offline Project
; puts The Offline Project in the Start menu (and on the Desktop if you tick it), and registers an uninstaller in
; Settings, Apps.
;
; What you make in the apps it carries is NOT in that folder. It lives in
;   %LOCALAPPDATA%\The Offline Project\storage
; so installing, updating and uninstalling never touch it; before each install a COPY of it is made in
;   %LOCALAPPDATA%\The Offline Project\backups\setup-<date and time>

#ifndef AppVersion
  #define AppVersion "1"
#endif
#ifndef SourceDir
  #define SourceDir "dist\TheOfflineProject"
#endif
#ifndef OutputDir
  #define OutputDir "out"
#endif

[Setup]
AppId={{6F2B7C1E-9A43-4D8E-B5E2-0FF1CE2026A1}
AppName=The Offline Project
AppVersion={#AppVersion}
AppVerName=The Offline Project, build {#AppVersion}
AppPublisher=Yannie D. Forest
AppCopyright=Copyright (c) 2026 Yannie D. Forest. All rights reserved.
DefaultDirName={localappdata}\Programs\The Offline Project
DefaultGroupName=The Offline Project
DisableProgramGroupPage=yes
DisableDirPage=yes
PrivilegesRequired=lowest
OutputDir={#OutputDir}
OutputBaseFilename=The-Offline-Project-{#AppVersion}-Windows-Setup
SetupIconFile=the-offline-project.ico
UninstallDisplayIcon={app}\TheOfflineProject.exe
UninstallDisplayName=The Offline Project
Compression=lzma2
SolidCompression=yes
LZMANumBlockThreads=4
WizardStyle=modern
CloseApplications=yes
RestartApplications=no
ArchitecturesInstallIn64BitMode=x64

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"
Name: "french"; MessagesFile: "compiler:Languages\French.isl"

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"

[Files]
Source: "{#SourceDir}\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[InstallDelete]
; an older build's site is taken away first, so no page of it is left beside the new one
Type: filesandordirs; Name: "{app}\_internal\site"

[Icons]
Name: "{userprograms}\The Offline Project"; Filename: "{app}\TheOfflineProject.exe"; WorkingDir: "{app}"; Comment: "The Offline Project, build {#AppVersion}"
Name: "{userdesktop}\The Offline Project"; Filename: "{app}\TheOfflineProject.exe"; WorkingDir: "{app}"; Comment: "The Offline Project, build {#AppVersion}"; Tasks: desktopicon

[Run]
Filename: "{app}\TheOfflineProject.exe"; Description: "{cm:LaunchProgram,The Offline Project}"; Flags: nowait postinstall skipifsilent

[UninstallRun]
Filename: "{sys}\taskkill.exe"; Parameters: "/F /IM ""TheOfflineProject.exe"" /T"; Flags: runhidden; RunOnceId: "StopTheOfflineProject"

[UninstallDelete]
Type: files; Name: "{app}\offline_project_crash.log"

[Code]
{ Before anything changes: close a running copy, and copy the folder that holds your work to backups. A copy only;
  nothing is moved or deleted. }
procedure CurStepChanged(CurStep: TSetupStep);
var
  Code: Integer;
  Src, Dst: String;
begin
  if CurStep = ssInstall then
  begin
    Exec(ExpandConstant('{sys}\taskkill.exe'), '/F /IM "TheOfflineProject.exe" /T', '', SW_HIDE, ewWaitUntilTerminated, Code);
    Src := ExpandConstant('{localappdata}\The Offline Project\storage');
    if DirExists(Src) then
    begin
      Dst := ExpandConstant('{localappdata}\The Offline Project\backups\setup-') + GetDateTimeString('yyyymmdd-hhnnss', #0, #0) + '\storage';
      Exec(ExpandConstant('{sys}\robocopy.exe'), '"' + Src + '" "' + Dst + '" /E /R:1 /W:1 /NFL /NDL /NJH /NJS /XD Cache "Code Cache" GPUCache DawnCache GrShaderCache ShaderCache',
           '', SW_HIDE, ewWaitUntilTerminated, Code);
    end;
  end;
end;
