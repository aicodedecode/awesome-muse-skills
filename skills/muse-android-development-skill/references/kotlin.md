# Kotlin rules

Follow the project's existing choices first. For a new app: Compose, MVVM, repository, Coroutines and Flow, Hilt, Room.

Layers: screen -> ViewModel -> repository -> DAO or API. No layer is skipped.

## State
```kotlin
sealed interface UiState {
    data object Loading : UiState
    data class Ready(val items: List<Item>) : UiState
    data class Error(val message: String) : UiState
}

class ItemsViewModel(repo: ItemRepository) : ViewModel() {
    val state: StateFlow<UiState> = repo.observeItems()
        .map<List<Item>, UiState> { UiState.Ready(it) }
        .catch { emit(UiState.Error(it.message ?: "Unknown error")) }
        .stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), UiState.Loading)
}
```
In the screen: `val state by viewModel.state.collectAsStateWithLifecycle()`.
An empty list gets its own message.

## Common mistakes to avoid
- `!!` (handle null instead)
- `GlobalScope`; use `viewModelScope`
- `catch (e: Exception)` around suspend calls without rethrowing `CancellationException`
- Disk or network work on the main thread
- Holding an Activity or View in a ViewModel
- Side effects directly in a composable; use `LaunchedEffect` or an event callback
- Hardcoded strings; use `stringResource`
- Changing a Room entity without a new version and migration
- Missing manifest permission or runtime permission request
