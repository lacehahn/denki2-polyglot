package jp.denki2

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.BackHandler
import androidx.activity.compose.setContent
import androidx.compose.foundation.*
import androidx.compose.foundation.gestures.detectTransformGestures
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.asImageBitmap
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.input.pointer.pointerInput
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.semantics.stateDescription
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.compose.ui.window.Dialog
import androidx.compose.ui.window.DialogProperties
import androidx.lifecycle.viewmodel.compose.viewModel
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext
import org.json.JSONArray
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale

class MainActivity: ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) { super.onCreate(savedInstanceState); setContent {
        MaterialTheme(colorScheme=lightColorScheme(primary=Color(0xFF125544),onPrimary=Color.White,background=Color.White,surface=Color.White,onSurface=Color(0xFF151A19),secondaryContainer=Color(0xFFE5F1EC))) {
            DenkiApp(viewModel())
        }
    } }
}
@Composable fun Action(text: String, onClick: ()->Unit) {
    OutlinedButton(onClick,Modifier.fillMaxWidth(),shape=RoundedCornerShape(12.dp), contentPadding=PaddingValues(16.dp)) { Text(text,Modifier.fillMaxWidth(),fontSize=16.sp) }
}
@Composable fun DenkiApp(m: AppModel) {
    BackHandler(m.screen!="home") { m.back() }
    // Kept above the screen switch so practice does not discard the detail offset.
    // Changing the concept creates a fresh state at the top.
    val conceptScroll=rememberSaveable(m.conceptId,saver=ScrollState.Saver) { ScrollState(0) }
    // Keep the loaded illustration across practice/detail switches, just like the scroll state.
    val diagramPath=m.conceptId?.let { m.diagrams?.pathFor(it) }
    val diagramBitmap=rememberAssetBitmap(diagramPath)
    var zoom by remember { mutableStateOf<String?>(null) }
    var source by remember { mutableStateOf<Question?>(null) }
    var confirmGrade by remember { mutableStateOf(false) }
    Scaffold(modifier=Modifier.fillMaxSize().safeDrawingPadding(),topBar={
        Column(Modifier.fillMaxWidth().background(Color.White).padding(horizontal=16.dp,vertical=8.dp)) {
            Row(verticalAlignment=Alignment.CenterVertically) {
                if(m.screen!="home") TextButton({m.back()}) { Text("戻る") }
                Text("第二種電気工事士",fontSize=20.sp,fontWeight=FontWeight.Bold,modifier=Modifier.weight(1f))
                if(!m.loading && m.screen=="tree" && m.conceptId!=null) {
                    FavoriteButton(m.isFavorite(m.conceptId!!)) { m.toggleFavorite(m.conceptId!!) }
                }
                if(m.screen=="home") TextButton({m.screen="about"}) { Text("About") }
            }
            if(m.busy) LinearProgressIndicator(Modifier.fillMaxWidth())
            HorizontalDivider()
        }
    },bottomBar={
        if(!m.loading && m.screen=="tree" && m.conceptId!=null) {
            val id=m.conceptId!!
            val navigation=m.detailNavigation
            Surface(tonalElevation=3.dp,shadowElevation=4.dp) {
                Row(Modifier.fillMaxWidth().padding(horizontal=16.dp,vertical=8.dp),
                    verticalAlignment=Alignment.CenterVertically,horizontalArrangement=Arrangement.spacedBy(8.dp)) {
                    OutlinedButton({m.moveConcept(-1)},enabled=navigation.previous(id)!=null,
                        modifier=Modifier.weight(1f).heightIn(min=48.dp)) { Text("← 前へ") }
                    Text("${navigation.indexOf(id)+1} / ${navigation.ordered.size}",fontWeight=FontWeight.Bold)
                    OutlinedButton({m.moveConcept(1)},enabled=navigation.next(id)!=null,
                        modifier=Modifier.weight(1f).heightIn(min=48.dp)) { Text("次へ →") }
                }
            }
        }
    }) { padding ->
        if(m.loading) Column(Modifier.padding(padding).padding(24.dp)) {
            Text(m.progress); Spacer(Modifier.height(16.dp)); CircularProgressIndicator()
        } else when(m.screen) {
            "home" -> Page(padding) {
                Text("今日の学びを、確かな力に。",fontSize=24.sp,fontWeight=FontWeight.Bold)
                Text("${m.concepts.size} ポイント / 自作学習図 ${m.diagrams?.paths?.size ?: 0} 枚")
                Action("学習　科目から学ぶ") {m.openTree(false)}
                if(m.questions.isNotEmpty()) {
                    Action("演習　ポイント別に解く") {m.openTree(true)}
                    Action("間違いノート　${m.wrong.size} 問") {m.screen="wrong"}
                }
                Action("過去問　公式PDFリンク") {m.screen="exams"}
                Action("お気に入り　${m.favorites.size}") {m.openFavorites()}
                Text("学習状況",fontSize=21.sp,fontWeight=FontWeight.Bold)
                Text("学習済み知識ポイント：${m.studied.size} / 132")
                Text("お気に入り：${m.favorites.size}")
                Text("直近の学習日："+if(m.lastStudiedAt==0L) "まだ記録がありません" else SimpleDateFormat("yyyy/MM/dd HH:mm",Locale.JAPAN).format(Date(m.lastStudiedAt)))
                Text("知識ポイントを開くと学習済みとして記録します。",fontSize=12.sp)

            }
            "tree" -> Page(padding, if(m.conceptId!=null) conceptScroll else rememberScrollState()) {
                Text(if(m.treePractice) "ポイント別演習" else "学習",fontSize=24.sp,fontWeight=FontWeight.Bold)
                when {
                    m.conceptId!=null -> {
                        val c=m.concepts.first{it.id==m.conceptId}
                        val chapter=m.chapters.first{it.id==c.chapterId}
                        Text(m.subjects.first{it.id==chapter.subjectId}.name,fontSize=12.sp)
                        Text(c.title,fontSize=22.sp,fontWeight=FontWeight.Bold)
                        Text("第${chapter.order+1}章 ${chapter.name}",fontSize=14.sp)
                        if(diagramPath!=null && diagramBitmap!=null) {
                            Column(Modifier.fillMaxWidth(),verticalArrangement=Arrangement.spacedBy(4.dp)) {
                                AssetImageContent(diagramBitmap,{zoom=diagramPath},null,"学習図を拡大")
                                Text("タップで拡大",fontSize=12.sp)
                            }
                        }
                        Text(c.body,lineHeight=28.sp)
                        JSONArray(c.formulas).strings().forEach { Text(it,fontSize=18.sp,fontWeight=FontWeight.Bold) }
                        Text("タグ："+JSONArray(c.tags).strings().joinToString(" / "))
                        TranslationSection(m,c.id)
                        Text("独自の学習本文は校閲待ちです。",fontSize=12.sp)
                        val related=m.related(c.id)
                        if(related.isNotEmpty()) Action("このポイントを演習（${related.size}問）") { m.practice(related,"tree") }
                    }
                    m.chapterId!=null -> { Text(m.chapters.first{it.id==m.chapterId}.name,fontSize=20.sp); m.concepts.filter{it.chapterId==m.chapterId}.forEach { c -> Action(c.title) { m.openConcept(c) } } }
                    m.subjectId!=null -> { Text(m.subjects.first{it.id==m.subjectId}.name,fontSize=20.sp); m.chapters.filter{it.subjectId==m.subjectId}.forEach { c -> Action(c.name) { m.chapterId=c.id } } }
                    else -> m.subjects.forEach { s -> Action(s.name) { m.subjectId=s.id } }
                }
            }
            "exams" -> Page(padding) {
                Text("過去問",fontSize=24.sp,fontWeight=FontWeight.Bold)
                Text("過去問題は公式サイトで無料公開されています。下のリンクからダウンロードしてください。")
                val context=LocalContext.current
                m.officialLinks.forEach { e ->
                    Text(e.label,fontSize=20.sp,fontWeight=FontWeight.Bold)
                    Text(e.description,fontSize=13.sp)
                    OutlinedButton({openOfficialPdf(context,e.url)}) {Text("公式サイトを開く")}
                    Spacer(Modifier.height(4.dp))
                }
                HorizontalDivider()
                Text("学習の流れ",fontSize=21.sp,fontWeight=FontWeight.Bold)
                Text("1. 知識ポイントで基礎を固める\n2. 公式サイトで過去問題を入手\n3. 間違えた分野をアプリで復習")

            }
            "favorites" -> FavoritesPage(m,padding)
            "wrong" -> WrongPage(m,padding)
            "question" -> {
                val q=m.sessionQuestions.getOrNull(m.position)
                if(q==null) Page(padding) {Text("対象の問題はありません。"); Action("戻る"){m.back()}}
                else key(q.id,m.review) { Page(padding) {
                    Text("${m.exams.find{it.id==q.examId}?.label()}　問 ${q.number}",fontSize=20.sp,fontWeight=FontWeight.Bold)
                    Text("${m.position+1} / ${m.sessionQuestions.size}　${m.subjects.find{it.id==q.subject}?.name}")
                    if(m.examAttempt!=null && !m.review) Text("残り時間 ${time(m.remaining)}　回答済 ${m.answers.size} / 50",fontWeight=FontWeight.Bold)
                    val contexts=JSONArray(q.contextFigures).strings()
                    contexts.forEach { path ->
                        val first=m.questions.filter { it.examId==q.examId && JSONArray(it.contextFigures).strings().contains(path) }.minOf{it.number}
                        if(q.number==first) { Text("共通資料・配線図"); AssetImage(path,{zoom=path}) }
                        else OutlinedButton({zoom=path}) {Text("共通資料・配線図を参照")}
                    }
                    Text("公式問題の画像（タップで拡大）",fontSize=12.sp)
                    AssetImage(q.figure,{zoom=q.figure})
                    val showAnswer=m.review || m.checked
                    m.choices.filter{it.questionId==q.id}.forEach { c ->
                        val selected=m.answers[q.id]==c.index
                        Column(Modifier.fillMaxWidth().border(if(selected) 3.dp else 1.dp,if(selected) MaterialTheme.colorScheme.primary else Color.LightGray,RoundedCornerShape(8.dp)).padding(8.dp)) {
                            Row(verticalAlignment=Alignment.CenterVertically) {
                                RadioButton(selected,{m.choose(q,c.index)},enabled=!showAnswer&&!m.busy)
                                Text("${listOf("① イ","② ロ","③ ハ","④ ニ")[c.index]}${if(showAnswer && c.index==q.answer) "　正解" else ""}")
                                if(selected) Text("　選択中",fontWeight=FontWeight.Bold)
                            }
                            c.figure?.let { path -> AssetImage(path,{zoom=path},180) }
                            if(!showAnswer) TextButton({m.choose(q,c.index)},enabled=!m.busy) { Text("この選択肢を選ぶ") }
                        }
                    }
                    var extracted by remember { mutableStateOf(false) }
                    TextButton({extracted=!extracted}) {Text(if(extracted) "抽出テキストを閉じる" else "抽出テキスト（補助）")}
                    if(extracted) { Text(q.textQuality); Text(q.stem); m.choices.filter{it.questionId==q.id}.forEach {Text(it.text)} }
                    if(showAnswer) {
                        val correct=m.answers[q.id]==q.answer
                        Text(if(correct) "正解です" else "不正解 / 未回答",fontSize=22.sp,fontWeight=FontWeight.Bold,color=if(correct) Color(0xFF125544) else Color(0xFFAA2020))
                        Text("正解：${listOf("① イ","② ロ","③ ハ","④ ニ")[q.answer]}",fontWeight=FontWeight.Bold)
                        Text("解説："+(q.explanation ?: "この問題の個別解説は未収録です。関連ポイントを参照してください。"))
                        m.links.filter{it.questionId==q.id}.mapNotNull{l->m.concepts.find{it.id==l.conceptId}}.forEach { c ->
                            var expanded by remember {mutableStateOf(false)}
                            TextButton({expanded=!expanded}) {Text("関連ポイント：${c.title}")}
                            if(expanded) {Text(c.body); Text("独自解説・校閲待ち / 関連付けは編集分類",fontSize=12.sp)}
                        }
                    }
                    OutlinedButton({source=q}) {Text("出典")}
                    if(m.examAttempt==null && !m.checked) Button({m.check()},enabled=m.answers[q.id]!=null&&!m.busy,modifier=Modifier.fillMaxWidth()) {Text("回答して採点")}
                    Row(horizontalArrangement=Arrangement.spacedBy(8.dp)) {
                        if(m.position>0 && (m.examAttempt!=null || m.review)) OutlinedButton({m.next(-1)}) {Text("前の問題")}
                        if(m.position<m.sessionQuestions.lastIndex) Button({m.next(1)},enabled=!m.busy&&(m.examAttempt!=null||showAnswer)) {Text("次の問題")}
                    }
                    if(m.examAttempt!=null && !m.review) Button({confirmGrade=true},enabled=!m.busy,modifier=Modifier.fillMaxWidth()) {Text("採点する")}
                    if(m.examAttempt==null) Action(if(m.returnScreen=="tree") "ポイントに戻る" else "間違いノートに戻る") {m.back()}
                } }
            }
            "result" -> Page(padding) {
                m.result?.let { a ->
                    Text("採点結果",fontSize=24.sp,fontWeight=FontWeight.Bold)
                    Text(m.exams.first{it.id==a.examId}.label())
                    Text("${a.score} / 100 点　${if(a.passed==true) "合格" else "不合格"}",fontSize=28.sp,fontWeight=FontWeight.Bold)
                    Text("分野別正答率（編集分類）",fontSize=19.sp)
                    m.subjects.forEach { s ->
                        val qs=m.sessionQuestions.filter{it.subject==s.id}; val n=qs.count{m.answers[it.id]==it.answer}
                        if(qs.isNotEmpty()) { Text("${s.name}：$n / ${qs.size}（${n*100/qs.size}%）"); LinearProgressIndicator(progress={n.toFloat()/qs.size},modifier=Modifier.fillMaxWidth()) }
                    }
                    Text("各問の解説・出典",fontSize=20.sp,fontWeight=FontWeight.Bold)
                    m.sessionQuestions.forEachIndexed { i,q -> Action("問 ${q.number}　${if(m.answers[q.id]==q.answer) "○ 正解" else "× 誤答 / 未回答"}") {m.reviewAt(i)} }
                }
            }
            "about" -> Page(padding) {
                Text("About / 設定",fontSize=24.sp,fontWeight=FontWeight.Bold)
                Text("第二種電気工事士 学習アプリ 公開版 1.0.0")
                Text("本アプリは一般財団法人電気技術者試験センターとは関係ありません。\n掲載している過去問題は、同センター公式サイトへのリンクです。")
                Text("過去問の本文・解答・画像・PDFは同梱していません。公式PDFは外部のブラウザまたはPDFビューアで開きます。アプリはPDFをダウンロード・キャッシュ・保存しません。")
                Text("独自の学習本文は校閲待ちです。")
                Text("知識ポイントと翻訳・学習図はオフラインで利用できます。公式PDFの閲覧には外部アプリ側で通信が必要です。")
                Text("収録：${m.subjects.size} 科目 / ${m.chapters.size} 章 / ${m.concepts.size} ポイント / 自作学習図 ${m.diagrams?.paths?.size ?: 0} 枚")

            }
        }
    }
    zoom?.let { path -> ZoomImage(path) {zoom=null} }
    source?.let { q -> AlertDialog(onDismissRequest={source=null},confirmButton={TextButton({source=null}){Text("閉じる")}}, title={Text("出典")},text={
        Column(Modifier.verticalScroll(rememberScrollState())) {
            Text("${m.exams.first{it.id==q.examId}.label()}　問 ${q.number} / PDF ${q.sourcePage} ページ")
            androidx.compose.foundation.text.selection.SelectionContainer { Column {
                listOf(q.sourceId,q.answerSourceId).forEach { id -> m.sources.find{it.id==id}?.let {Text(it.title); Text(it.url)} }
            } }
            Text("一般財団法人電気技術者試験センター\n原画像の切り出し・縮小・WebP 変換")
        }
    }) }
    if(confirmGrade) AlertDialog(onDismissRequest={confirmGrade=false},title={Text("採点しますか？")},text={Text("回答済 ${m.answers.size} / 50 問。未回答は誤答となり、採点後は回答を変更できません。")},confirmButton={TextButton({confirmGrade=false;m.finish()}){Text("採点する")}},dismissButton={TextButton({confirmGrade=false}){Text("回答を続ける")}})
    m.error?.let { message -> AlertDialog(onDismissRequest={if(!m.loading)m.error=null},title={Text(if(m.loading) "データ取り込みに失敗しました" else "処理に失敗しました")},text={Text(message)},confirmButton={TextButton({if(m.loading)m.initialize() else m.error=null}){Text(if(m.loading) "再試行" else "閉じる")}}) }
}
@Composable fun Page(padding: PaddingValues, scrollState: ScrollState=rememberScrollState(), content: @Composable ColumnScope.()->Unit) {
    Column(Modifier.padding(padding).fillMaxSize().verticalScroll(scrollState).padding(20.dp),verticalArrangement=Arrangement.spacedBy(14.dp),content=content)
}
@Composable fun WrongPage(m: AppModel,padding: PaddingValues) {
    var subject by remember {mutableStateOf<String?>(null)}; var year by remember {mutableStateOf<Int?>(null)}
    val rows=m.wrong.mapNotNull{w->m.questions.find{it.id==w.questionId}?.let{it to w}}.filter{(q,_)->(subject==null||q.subject==subject)&&(year==null||m.exams.first{it.id==q.examId}.year==year)}
    LazyColumn(Modifier.padding(padding).fillMaxSize(),contentPadding=PaddingValues(20.dp),verticalArrangement=Arrangement.spacedBy(12.dp)) {
        item {Text("間違いノート",fontSize=24.sp,fontWeight=FontWeight.Bold)}
        item { FilterMenu("科目",m.subjects.map{it.id to it.name},subject) {subject=it} }
        item { FilterMenu("年度",m.exams.map{it.year}.distinct().map{it.toString() to "${it}年"},year?.toString()) {year=it?.toInt()} }
        item {Text("${rows.size} 問。正解しても記録は残ります。")}
        if(rows.isNotEmpty()) item {Action("絞り込んだ問題をもう一度解く") {m.practice(rows.map{it.first},"wrong")}}
        items(rows,key={it.first.id}) { (q,w) -> Action("${m.exams.first{it.id==q.examId}.label()} 問 ${q.number}\n誤答 ${w.wrongCount} 回 / ${date(w.lastWrongAt)}") {m.practice(listOf(q),"wrong")} }
    }
}
@Composable fun FilterMenu(label: String, values: List<Pair<String,String>>, value: String?, change: (String?)->Unit) {
    var open by remember {mutableStateOf(false)}
    Box { OutlinedButton({open=true}) {Text("$label：${values.find{it.first==value}?.second ?: "すべて"}")}
        DropdownMenu(open,{open=false}) {DropdownMenuItem(text={Text("すべて")},onClick={change(null);open=false}); values.forEach{(id,name)-> DropdownMenuItem(text={Text(name)},onClick={change(id);open=false})} }
    }
}
@Composable fun rememberAssetBitmap(path: String?): androidx.compose.ui.graphics.ImageBitmap? {
    val assets=LocalContext.current.assets
    // Key the state itself so a newly selected point never displays the previous image.
    return key(path) {
        val bitmap by produceState<androidx.compose.ui.graphics.ImageBitmap?>(null,path) {
            value=withContext(Dispatchers.IO) { path?.let { decodeAssetBitmap(assets,it)?.asImageBitmap() } }
        }
        bitmap
    }
}
@Composable fun AssetImageContent(bitmap: androidx.compose.ui.graphics.ImageBitmap, enlarge: ()->Unit,
    maxHeight: Int?, description: String="原画像を拡大") {
    val size=if(maxHeight==null) Modifier.aspectRatio(bitmap.width.toFloat()/bitmap.height)
        else Modifier.heightIn(min=48.dp,max=maxHeight.dp)
    Image(bitmap,description,Modifier.fillMaxWidth().then(size).clickable(onClick=enlarge),contentScale=ContentScale.Fit)
}
@Composable fun AssetImage(path: String, enlarge: ()->Unit, maxHeight: Int=420) {
    val bitmap=rememberAssetBitmap(path)
    if(bitmap!=null) AssetImageContent(bitmap,enlarge,maxHeight)
    else if(!path.startsWith("diagrams/")) Text("画像を読み込み中（表示されない場合は assets を確認してください）",Modifier.clickable(onClick=enlarge))
}
@Composable fun ZoomImage(path: String, close: ()->Unit) {
    var scale by remember(path){mutableFloatStateOf(1f)}; var x by remember(path){mutableFloatStateOf(0f)}; var y by remember(path){mutableFloatStateOf(0f)}
    Dialog(close,properties=DialogProperties(usePlatformDefaultWidth=false,decorFitsSystemWindows=false)) {
        Column(Modifier.fillMaxSize().background(Color.White).safeDrawingPadding()) {
            Row(verticalAlignment=Alignment.CenterVertically) { TextButton(close){Text("閉じる")}; Text("ピンチで拡大・ドラッグで移動",Modifier.weight(1f),fontSize=12.sp); TextButton({scale=1f;x=0f;y=0f}){Text("リセット")} }
            Box(Modifier.weight(1f).fillMaxWidth().clipToBoundsCompat().pointerInput(path){detectTransformGestures { _,pan,zoom,_ -> scale=(scale*zoom).coerceIn(1f,12f); x+=pan.x; y+=pan.y }},contentAlignment=Alignment.Center) {
                Box(Modifier.graphicsLayer(scaleX=scale,scaleY=scale,translationX=x,translationY=y)) {AssetImage(path,{},2000)}
            }
        }
    }
}
fun Modifier.clipToBoundsCompat() = this.then(Modifier.graphicsLayer(clip=true))
fun time(seconds: Long) = "%02d:%02d:%02d".format(seconds/3600,seconds/60%60,seconds%60)
fun date(ms: Long) = SimpleDateFormat("MM/dd HH:mm",Locale.JAPAN).format(Date(ms))

@Composable fun FavoriteButton(saved: Boolean, onClick: ()->Unit) {
    IconButton(onClick,Modifier.semantics {
        contentDescription=if(saved) "お気に入りから解除" else "お気に入りに追加"
        stateDescription=if(saved) "保存済み" else "未保存"
    }) { Text(if(saved) "★" else "☆",fontSize=28.sp,color=MaterialTheme.colorScheme.primary) }
}
@Composable fun FavoritesPage(m: AppModel,padding: PaddingValues) {
    val rows=m.favoriteConcepts
    LazyColumn(Modifier.padding(padding).fillMaxSize(),contentPadding=PaddingValues(20.dp),verticalArrangement=Arrangement.spacedBy(12.dp)) {
        item { Text("お気に入り　${rows.size}",fontSize=24.sp,fontWeight=FontWeight.Bold) }
        if(rows.isEmpty()) item { Text("まだお気に入りがありません。学習画面で☆を押すと追加できます。") }
        items(rows,key={it.id}) { c ->
            val chapter=m.chapters.first{it.id==c.chapterId}
            val subject=m.subjects.first{it.id==chapter.subjectId}
            Row(Modifier.fillMaxWidth(),verticalAlignment=Alignment.CenterVertically) {
                OutlinedButton({m.openFavorite(c)},Modifier.weight(1f),shape=RoundedCornerShape(12.dp),contentPadding=PaddingValues(16.dp)) {
                    Text("${subject.name} › ${chapter.name} › ${c.title}",Modifier.fillMaxWidth())
                }
                FavoriteButton(true) {m.toggleFavorite(c.id)}
            }
        }
    }
}

@OptIn(androidx.compose.foundation.layout.ExperimentalLayoutApi::class)
@Composable fun TranslationSection(m: AppModel, conceptId: String) {
    val langs = listOf("zh" to "中文", "vi" to "Tiếng Việt", "my" to "မြန်မာ", "ne" to "नेपाली")
    val available = langs.filter { m.translationOf(conceptId, it.first) != null }
    if (available.isEmpty()) return
    Column(Modifier.fillMaxWidth(),verticalArrangement=Arrangement.spacedBy(8.dp)) {
        HorizontalDivider()
        FlowRow(horizontalArrangement=Arrangement.spacedBy(8.dp), verticalArrangement=Arrangement.spacedBy(4.dp)) {
            available.forEach { (code,label) ->
                val isCurrent = m.lang == code
                OutlinedButton(
                    onClick = { m.toggleLang(code) },
                    modifier = Modifier.semantics {
                        stateDescription = if (isCurrent) "$label を表示中" else "$label は折りたたみ"
                    }
                ) { Text(if (isCurrent) "$label ▴" else label) }
            }
        }
        m.translationOf(conceptId, m.lang)?.let { (title, body) ->
            Text(title,fontSize=22.sp,fontWeight=FontWeight.Bold)
            Text(body,lineHeight=28.sp)
        }
        HorizontalDivider()
    }
}
