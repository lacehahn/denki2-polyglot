package jp.denki2

/** Subject and concept lists use the import order returned by Room (ORDER BY rowid).
 * Chapter order is local to each subject. No chapter/subject boundary stops traversal.
 */
class ConceptNavigation(val ordered: List<Concept>) {
    constructor(subjects: List<Subject>, chapters: List<Chapter>, concepts: List<Concept>): this(subjects.flatMap { subject ->
        chapters.filter { it.subjectId == subject.id }.sortedBy { it.order }.flatMap { chapter ->
            concepts.filter { it.chapterId == chapter.id }
        }
    }
    )
    private val indices = ordered.mapIndexed { index, concept -> concept.id to index }.toMap()
    fun indexOf(id: String): Int = indices[id] ?: -1
    fun previous(id: String): Concept? = indices[id]?.let { ordered.getOrNull(it - 1) }
    fun next(id: String): Concept? = indices[id]?.let { ordered.getOrNull(it + 1) }
}
