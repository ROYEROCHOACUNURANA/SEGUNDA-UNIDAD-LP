from pathlib import Path
from tempfile import TemporaryDirectory
import os,sys,subprocess,re,sqlite3,time,json,uuid,datetime,shutil
from urllib.request import urlopen
from urllib.parse import urlencode
from urllib.error import HTTPError
from html import unescape
src=Path(sys.argv[1]).resolve()
with TemporaryDirectory(prefix='mi-ritmo-prueba-') as td:
    temp=Path(td); shutil.copyfile(src,temp/'Mi_Ritmo.py')
    environ={k:v for k,v in os.environ.items() if k not in ('GEMINI_API_KEY','OPENAI_API_KEY')};environ['BROWSER']='false'
    proc=subprocess.Popen([sys.executable,'Mi_Ritmo.py'],cwd=temp,env=environ,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
    try:
        base=re.search(r'https?://127\.0\.0\.1:\d+',proc.stdout.readline()).group()
        def req(path,form=None):
            with urlopen(base+path,None if form is None else urlencode(form).encode(),timeout=5) as r:
                return r.status,r.read().decode()
        outputs={}
        for pr in ['/','/perfil','/habilidades','/tienda','/planificador']:
            st,html=req(pr); assert st==200 and 'Mi Ritmo' in html;outputs[pr]=st
        print('Pantallas:',outputs)
        html=req('/')[1]
        token=unescape(re.search(r'name="token" value="([^"]+)"',html).group(1))
        d=datetime.date.today().isoformat()
        mid=str(uuid.uuid4())
        form=dict(token=token,id=mid,nombre='Repasar ecuaciones (demo)',area='Académico',habilidad='Conocimiento',inicio=d,fin='',plazo='',hora='16:20',frecuencia='Diaria',minutos=25,xp=30,monedas=15,vida=0,energia=0,dificultad='Media')
        assert req('/crear-mision',form)[0]==200
        with sqlite3.connect(temp/'mi_ritmo.sqlite3') as db:
            row=db.execute('SELECT nombre,hora,minutos FROM misiones WHERE id=?',(mid,)).fetchone()
            assert row==('Repasar ecuaciones (demo)','16:20',25)
            print('Misión guardada:',row)
        def api(path,**kw): return json.loads(req('/api/'+path,dict(token=token,mision=mid,**kw))[1])
        assert api('timer',duracion_seg=1500,restante_seg=1500,estado='corriendo')['restante_seg']==1500
        time.sleep(.25)
        assert api('timer',duracion_seg=1500,restante_seg=1499,estado='pausado')['estado']=='pausado'
        with sqlite3.connect(temp/'mi_ritmo.sqlite3') as db:
            ts=db.execute('SELECT restante_seg,estado FROM tarea_sesion WHERE mision_id=?',(mid,)).fetchone()
            assert ts==(1499,'pausado')
            print('Temporizador guardado:',ts)
        case=dict(id=str(uuid.uuid4()),estado='Hecha',fecha=d)
        done=api('resolver',**case)
        assert (done.get('xp_ganado'),done.get('monedas_ganadas')) in [(30,15),(45,22)]
        igual=api('resolver',**case); assert igual['repetida']
        with sqlite3.connect(temp/'mi_ritmo.sqlite3') as db:
            count=db.execute('SELECT count(*) FROM acciones WHERE id=?',(case['id'],)).fetchone()[0]
            assert count==1
        print('Cierre y repetición:',{k:done[k] for k in ['xp_ganado','monedas_ganadas','critico']}, 'acciones=',count)
        corto=api('evidencia-ia',texto_evidencia='x=4',enlace='',imagen_b64='')
        assert 'corrección' in corto['ai_estado'] and not corto['bono_otorgado'] and 'local' in corto['modo']
        print('Tutor por reglas sin API:',corto['ai_estado'],'bono=',corto['bono_otorgado'])
        print('QA completa. Solo se usó una base temporal con datos de prueba.')
    finally:
        proc.terminate();proc.wait(timeout=4)
