"""Editor de tradução do The FamiRes."""
import tkinter as tk
from tkinter import ttk, messagebox
import sys, json, os, shutil, unicodedata, re, subprocess
from pathlib import Path
from datetime import datetime
frozen=getattr(sys,'frozen',False)
root=Path(sys.executable).parent if frozen else Path(__file__).resolve().parents[1]
groups=dict(zip(['Textos e eventos','Interface','Cartão de memória','Gráficos','Vídeos finais'],['ptbr','interface','cartao','graficos','finais']))
def path(g):return root/'Textos'/(g+'.json')
def read(g):return json.loads(path(g).read_text('utf8'))
def norm(s):return unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode()
def check(g,k,before,s):
 if not s.strip() and s!=before:raise ValueError('Preencha o texto.')
 if g=='finais':
  from video import faixa
  faixa(s,64,1,10)
  return
 if re.findall(r'%[-0-9]*l?[ds]',s)!=re.findall(r'%[-0-9]*l?[ds]',before):
  raise ValueError('Preserve os marcadores como %s e %d, na mesma ordem.')
 bad={c for c in s if c in '#$&@^_\x60{|}~;<>' or not (32<=ord(c)<=126 or c in 'áçúíéàêãôÓõóâÁ\n')}
 if bad:raise ValueError('Caracteres sem suporte: '+repr(''.join(sorted(bad))))
 limit=limits.get(g,{}).get(k)
 if limit and len(s)>limit:raise ValueError(f'Limite de {limit} caracteres para este campo.')
 if g!='ptbr' and s.count('\n')>before.count('\n'):raise ValueError('Não acrescente mais linhas neste campo.')
def main():
 global limits
 limits=read('limites')
 data={g:read(g) for g in groups.values()}
 win=tk.Tk()
 win.title('The FamiRes  •  Editor de tradução PT-BR')
 win.geometry('940x635')
 win.minsize(760,520)
 win.columnconfigure(0,weight=1)
 win.rowconfigure(2,weight=1)
 tk.Label(win,text='  THE FAMIRES    /    Tradução PT-BR',font=('Segoe UI',16,'bold'),anchor='w',bg='#143745',fg='white',pady=10).grid(sticky='ew')
 bar=ttk.Frame(win,padding=10);bar.grid(sticky='ew');bar.columnconfigure(2,weight=1)
 group=ttk.Combobox(bar,values=list(groups),state='readonly',width=23);group.current(0);group.grid(row=0,column=0)
 ttk.Label(bar,text='   Buscar   ').grid(row=0,column=1)
 query=tk.StringVar();ttk.Entry(bar,textvariable=query).grid(row=0,column=2,sticky='ew')
 body=ttk.Frame(win,padding=10);body.grid(sticky='nsew');body.rowconfigure(0,weight=1);body.columnconfigure(2,weight=1)
 box=tk.Listbox(body,width=42,exportselection=False,font=('Segoe UI',10),selectbackground='#176957',activestyle='none')
 box.grid(row=0,column=0,sticky='ns')
 scroll=ttk.Scrollbar(body,command=box.yview);scroll.grid(row=0,column=1,sticky='ns');box.config(yscrollcommand=scroll.set)
 pane=ttk.Frame(body,padding=(15,0));pane.grid(row=0,column=2,sticky='nsew');pane.columnconfigure(0,weight=1);pane.rowconfigure(3,weight=1)
 label=ttk.Label(pane,font=('Segoe UI',11,'bold'));label.grid(sticky='w')
 old=tk.Text(pane,width=30,height=6,wrap='word',bg='#e5eeee',relief='flat',padx=8,pady=8);old.grid(sticky='ew')
 ttk.Label(pane,text='Tradução',padding=(0,8)).grid(sticky='w')
 edit=tk.Text(pane,width=30,height=6,font=('Consolas',12),undo=True,wrap='word',padx=8,pady=8);edit.grid(sticky='nsew')
 meter=ttk.Label(pane);meter.grid(sticky='w')
 status=tk.StringVar(value='Selecione uma entrada. Ctrl+S salva com cópia de segurança.')
 footer=ttk.Frame(win,padding=10);footer.grid(sticky='ew')
 ttk.Label(win,textvariable=status,padding=8).grid(sticky='ew')
 active=None;keys=[];proc=None
 def current():return edit.get('1.0','end-1c')
 def dirty():return active and current()!=data[active[0]][active[1]]
 def save(*args):
  if not dirty():return True
  g,k=active
  if read(g)!=data[g]:
   messagebox.showerror('Arquivo alterado','Reabra o editor para carregar as alterações externas.');return False
  try:
   s=current();check(g,k,data[g][k],s)
   p=path(g);folder=root/'Edicoes'/'Backups';folder.mkdir(exist_ok=True,parents=True)
   shutil.copy2(p,folder/(datetime.now().strftime('%Y%m%d-%H%M%S-%f')+'-'+p.name))
   tmp=p.with_suffix('.tmp');tmp.write_text(json.dumps({**data[g],k:s},ensure_ascii=False,indent=2),'utf8');tmp.replace(p)
   data[g][k]=s;status.set('Texto salvo. Gere a ROM para aplicar as mudanças.')
   refresh();return True
  except Exception as e:messagebox.showerror('Não foi possível salvar',str(e));return False
 def leave():
  if not dirty():return True
  yes=messagebox.askyesnocancel('Edição','Salvar a alteração antes de sair desta entrada?')
  return yes is False or (yes and save())
 def count(*args):
  if active:
   g,k=active;s=current()
   meter.config(text=f'{len(s)} caracteres   •   Maior linha: {max(map(len,s.split(chr(10))))}   •   Limite: {limits.get(g,{}).get(k,"compilador")}')
 def show(g,k):
  nonlocal active
  active=g,k;label.config(text=f'Texto salvo   /   {g}   /   {k}')
  for w in (old,edit):
   w.config(state='normal');w.delete('1.0','end');w.insert('1.0',data[g][k]);w.edit_reset()
  old.config(state='disabled');count()
 def refresh(*args):
  nonlocal keys
  g=groups[group.get()];q=norm(query.get())
  keys=[k for k,s in data[g].items() if q in norm(k+' '+s)]
  box.delete(0,'end')
  for k in keys:box.insert('end',k+'   '+data[g][k].replace('\n',' ')[:48])
  if active and active[0]==g and active[1] in keys:
   i=keys.index(active[1]);box.selection_set(i);box.see(i)
   if not dirty() and not (proc and proc.poll() is None):show(*active)
 def choose(event):
  if not box.curselection():return
  pair=groups[group.get()],keys[box.curselection()[0]]
  if proc and proc.poll() is None:return
  if pair!=active and leave():show(*pair)
 def poll():
  if proc.poll() is None:win.after(500,poll);return
  build.config(state='normal');edit.config(state='normal')
  status.set('ROM e patch gerados e verificados.' if not proc.returncode else 'Falha na compilação.')
  if proc.returncode:messagebox.showerror('Falha',log.with_name('resultado.txt').read_text('utf8',errors='replace')[-650:])
 log=root/'Edicoes'/'compilacao.txt'
 def generate():
  nonlocal proc
  if not save():return
  log.parent.mkdir(exist_ok=True)
  cmd=[sys.executable]+([] if frozen else [__file__])+['--gerar']
  with log.open('w') as out:
   proc=subprocess.Popen(cmd,stdout=out,stderr=out,creationflags=subprocess.CREATE_NO_WINDOW)
  build.config(state='disabled');edit.config(state='disabled');status.set('Gerando ROM, vídeos e patch…');poll()
 def close():
  if proc and proc.poll() is None:messagebox.showinfo('Aguarde','Geração em andamento.');return
  if leave():win.destroy()
 for name,fn in [('Salvar texto',save),('Desfazer edição',lambda:show(*active) if not proc or proc.poll()!=None else None),('Abrir pasta',lambda:os.startfile(root))]:
  ttk.Button(footer,text=name,command=fn).pack(side='left',padx=5)
 build=ttk.Button(footer,text='Gerar ROM e patch',command=generate);build.pack(side='right')
 group.bind('<<ComboboxSelected>>',refresh);query.trace_add('write',refresh)
 box.bind('<<ListboxSelect>>',choose);edit.bind('<KeyRelease>',count);win.bind('<Control-s>',save)
 win.protocol('WM_DELETE_WINDOW',close);show('ptbr',next(iter(data['ptbr'])));refresh()
 if '--teste' in sys.argv:
  for g,items in data.items():
   for k,s in items.items():check(g,k,s,s)
   show(g,next(iter(items)))
  win.update();win.destroy();return
 win.mainloop()
if __name__=='__main__':
 if '--gerar' in sys.argv:
  import contextlib,traceback
  (root/'Edicoes').mkdir(exist_ok=True)
  with (root/'Edicoes'/'resultado.txt').open('w',encoding='utf8') as out,contextlib.redirect_stdout(out):
   try:
    p=root/'Ferramentas'/'compilar.py'
    exec(compile(p.read_text('utf8'),str(p),'exec'),{'__file__':str(p),'__name__':'__main__'})
   except Exception:
    traceback.print_exc(file=out);raise SystemExit(1)
 else:main()
