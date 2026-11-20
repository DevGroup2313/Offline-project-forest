; LUCERNA  |  Copyright (c) 2026 Yannie D. Forest. All rights reserved.
; NO LICENCE IS GRANTED. See LICENCE.txt.
;
; The Windows installer, made the way Carpe Diem's and Inkwell's are: built by Inno Setup on GitHub's Windows machine
; from the folder build of Lucerna (dist_installed\Lucerna). It installs for the current user only, with no
; administrator password, into
;   %LOCALAPPDATA%\Programs\Lucerna
; puts Lucerna in the Start menu (and on the Desktop if you tick it), and registers an uninstaller in Settings, Apps.
;
; Your library is NOT in that folder. It lives in
;   %LOCALAPPDATA%\Lucerna\storage
; so installing, updating and uninstalling never touch it; before each install a COPY of it is made in
;   %LOCALAPPDATA%\Lucerna\backups\setup-<date and time>

#ifndef AppVersion
  #define AppVersion "100"
#endif
#ifndef SourceDir
  #define SourceDir "..\dist_installed\Lucerna"
#endif
#ifndef OutputDir
  #define OutputDir "..\dist"
#endif

[Setup]
AppId={{B0D1407E-5CED-5190-B548-C3377C7531A3}
AppName=Lucerna
AppVersion={#AppVersion}
AppVerName=Lucerna, build {#AppVersion}
AppPublisher=Yannie D. Forest
AppCopyright=Copyright (c) 2026 Yannie D. Forest. All rights reserved.
DefaultDirName={localappdata}\Programs\Lucerna
DefaultGroupName=Lucerna
DisableProgramGroupPage=yes
DisableDirPage=yes
PrivilegesRequired=lowest
OutputDir={#OutputDir}
OutputBaseFilename=Lucerna-{#AppVersion}-Windows-Setup
SetupIconFile=..\lucerna.ico
UninstallDisplayIcon={app}\Lucerna.exe
UninstallDisplayName=Lucerna
Compression=lzma2/max
SolidCompression=yes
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

[Icons]
Name: "{userprograms}\Lucerna"; Filename: "{app}\Lucerna.exe"; WorkingDir: "{app}"; Comment: "Lucerna, build {#AppVersion}"
Name: "{userdesktop}\Lucerna"; Filename: "{app}\Lucerna.exe"; WorkingDir: "{app}"; Comment: "Lucerna, build {#AppVersion}"; Tasks: desktopicon

[Run]
Filename: "{app}\Lucerna.exe"; Description: "{cm:LaunchProgram,Lucerna}"; Flags: nowait postinstall skipifsilent

[UninstallRun]
Filename: "{sys}\taskkill.exe"; Parameters: "/F /IM ""Lucerna.exe"" /T"; Flags: runhidden; RunOnceId: "StopLucerna"

[UninstallDelete]
Type: files; Name: "{app}\lucerna_crash.log"

[Code]
{ Before anything changes: close a running Lucerna, and copy the folder that holds your library to backups. A copy
  only; nothing is moved or deleted. }
procedure CurStepChanged(CurStep: TSetupStep);
var
  Code: Integer;
  Src, Dst: String;
begin
  if CurStep = ssInstall then
  begin
    Exec(ExpandConstant('{sys}\taskkill.exe'), '/F /IM "Lucerna.exe" /T', '', SW_HIDE, ewWaitUntilTerminated, Code);
    Src := ExpandConstant('{localappdata}\Lucerna\storage');
    if DirExists(Src) then
    begin
      Dst := ExpandConstant('{localappdata}\Lucerna\backups\setup-') + GetDateTimeString('yyyymmdd-hhnnss', #0, #0) + '\storage';
      Exec(ExpandConstant('{sys}\robocopy.exe'), '"' + Src + '" "' + Dst + '" /E /R:1 /W:1 /NFL /NDL /NJH /NJS /XD Cache "Code Cache" GPUCache DawnCache GrShaderCache ShaderCache',
           '', SW_HIDE, ewWaitUntilTerminated, Code);
    end;
  end;
end;
