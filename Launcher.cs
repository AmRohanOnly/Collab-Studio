using System;
using System.Diagnostics;
using System.IO;
using System.Windows.Forms;
class Launcher {
 [STAThread] static void Main(){
 var root=AppDomain.CurrentDomain.BaseDirectory;
 var exe=Path.Combine(root,@"runtime\pythonw.exe");
 if(!File.Exists(exe)){MessageBox.Show("Extract the entire ZIP before launching Qwen Studio.");return;}
 var info=new ProcessStartInfo(exe,"-X utf8 -B bootstrap.py"){WorkingDirectory=root, UseShellExecute=false,CreateNoWindow=true};
 Process.Start(info);
 }
}

