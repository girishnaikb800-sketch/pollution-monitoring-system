import os, re

res_dir = 'environmental_pollution_system/android_app/app/src/main/res/layout'
kt_dir = 'environmental_pollution_system/android_app/app/src/main/java/com/ecopulse/app'

id_to_tag = {}
for f in os.listdir(res_dir):
    if f.endswith('.xml'):
        p = os.path.join(res_dir, f)
        with open(p, 'r', encoding='utf-8') as fp:
            cur_tag = None
            for line in fp:
                tag_match = re.search(r'<([a-zA-Z0-9_\.]+)', line)
                if tag_match and not line.strip().startswith('</'):
                    t = tag_match.group(1)
                    if t not in ('LinearLayout', 'RelativeLayout', 'FrameLayout', 'androidx.cardview.widget.CardView', 'ScrollView', 'HorizontalScrollView', 'androidx.core.widget.NestedScrollView'):
                        cur_tag = t
                    else:
                        cur_tag = t
                id_m = re.search(r'android:id="@\+id/([a-zA-Z0-9_]+)"', line)
                if id_m:
                    id_to_tag[id_m.group(1)] = (cur_tag, f)

for f in sorted(os.listdir(kt_dir)):
    if f.endswith('.kt'):
        p = os.path.join(kt_dir, f)
        with open(p, 'r', encoding='utf-8') as fp:
            c = fp.read()
            vars_defined = dict(re.findall(r'private\s+(?:lateinit\s+)?var\s+([a-zA-Z0-9_]+)\s*:\s*([a-zA-Z0-9_\.\?]+)', c))
            finds = re.findall(r'([a-zA-Z0-9_]+)\s*=\s*(?:view\.)?findViewById\s*(?:\<([a-zA-Z0-9_]+)\>)?\s*\(R\.id\.([a-zA-Z0-9_]+)\)', c)
            for var_name, explicit_type, view_id in finds:
                target_type = explicit_type or vars_defined.get(var_name, 'Unknown')
                xml_info = id_to_tag.get(view_id, ('None', 'None'))
                tag, xml_file = xml_info
                # Check for possible mismatch
                mismatch = False
                if target_type == 'AqiGaugeView' and tag != 'com.ecopulse.app.AqiGaugeView':
                    mismatch = True
                elif target_type == 'Button' and tag != 'Button':
                    mismatch = True
                elif target_type == 'EditText' and tag != 'EditText':
                    mismatch = True
                elif target_type == 'ImageView' and tag != 'ImageView':
                    mismatch = True
                elif target_type == 'TextView' and tag != 'TextView':
                    mismatch = True
                elif target_type == 'WebView' and tag != 'WebView':
                    mismatch = True
                
                status = "MISMATCH!" if mismatch else "OK"
                if mismatch:
                    print(f"[{status}] {f}: {var_name} ({target_type}) <=> <{tag}> in {xml_file} (id: {view_id})")
